import secrets
from datetime import timedelta
from passlib.context import CryptContext
from odoo import models, fields, api
from odoo.exceptions import ValidationError, UserError

CRYPT = CryptContext(schemes=['pbkdf2_sha512'], pbkdf2_sha512__default_rounds=210000)


class Program(models.Model):
    _name = 'smu.co.program'
    _description = 'SMU Co-Curricular Program'
    _order = 'name'

    name = fields.Char(required=True)
    code = fields.Char(required=True, index=True)
    description = fields.Text()
    active = fields.Boolean(default=True)
    _code_unique = models.Constraint('UNIQUE(code)', 'Program code already exists.')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('code'):
                vals['code'] = vals['code'].strip().upper()
        return super().create(vals_list)

    def write(self, vals):
        if vals.get('code'):
            vals['code'] = vals['code'].strip().upper()
        return super().write(vals)


class PortalAccount(models.Model):
    _name = 'smu.co.account'
    _description = 'SMU Portal Account'
    _order = 'name'

    name = fields.Char(required=True)
    username = fields.Char(required=True, index=True)
    role = fields.Selection([('student', 'Student'), ('supervisor', 'Supervisor'), ('admin', 'Admin')], required=True, default='student')
    password_hash = fields.Char(groups='base.group_system', copy=False)
    password = fields.Char(string='Set / Reset Password', compute='_compute_password', inverse='_inverse_password', store=False)
    student_number = fields.Char()
    email = fields.Char()
    program_id = fields.Many2one('smu.co.program', string='Program', ondelete='restrict')
    # Kept for backward compatibility with the original Engineering data.
    track = fields.Selection([('it', 'IT Engineering'), ('ce', 'Communication Engineering')], string='Engineering track')
    year = fields.Integer(default=1)
    semester = fields.Integer(default=1)
    active = fields.Boolean(default=True)
    supervisor_ids = fields.Many2many('smu.co.account', 'smu_co_supervision_rel', 'student_id', 'supervisor_id', string='Assigned supervisors', domain="[('role','=','supervisor')]")
    _username_unique = models.Constraint('UNIQUE(username)', 'Username already exists.')

    @api.depends('password_hash')
    def _compute_password(self):
        for record in self:
            record.password = False

    def _inverse_password(self):
        for record in self:
            if record.password:
                if len(record.password) < 8:
                    raise ValidationError('Password must have at least 8 characters.')
                record.password_hash = CRYPT.hash(record.password)

    @api.constrains('role', 'year', 'semester', 'supervisor_ids', 'program_id', 'track')
    def _valid(self):
        for record in self:
            if record.role == 'student' and any(s.role != 'supervisor' for s in record.supervisor_ids):
                raise ValidationError('Only supervisors may be assigned to a student.')
            if record.role == 'student' and (record.year < 1 or record.year > 8 or record.semester < 1 or record.semester > 16):
                raise ValidationError('Year must be 1–8 and semester 1–16.')
            if record.role == 'student' and record.program_id and record.program_id.code == 'ENG' and not record.track:
                raise ValidationError('Select the Engineering track for this student (IT Engineering or Communication Engineering).')
            if record.program_id and record.program_id.code != 'ENG' and record.track:
                raise ValidationError('Engineering track can only be used with the Engineering program.')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if 'username' in vals:
                vals['username'] = vals['username'].strip().lower()
        return super().create(vals_list)

    def write(self, vals):
        if 'username' in vals:
            vals['username'] = vals['username'].strip().lower()
        return super().write(vals)

    def check_password(self, password):
        self.ensure_one()
        try:
            return bool(self.password_hash and CRYPT.verify(password, self.password_hash))
        except (ValueError, TypeError):
            return False


class LoginSession(models.Model):
    _name = 'smu.co.session'
    _description = 'SMU Portal Session'

    account_id = fields.Many2one('smu.co.account', required=True, ondelete='cascade')
    token = fields.Char(required=True, index=True)
    expires = fields.Datetime(required=True)
    _token_unique = models.Constraint('UNIQUE(token)', 'Session token must be unique.')

    @api.model
    def open_session(self, account):
        token = secrets.token_urlsafe(40)
        self.sudo().create({'account_id': account.id, 'token': token, 'expires': fields.Datetime.now() + timedelta(hours=10)})
        return token


class TaskTemplate(models.Model):
    _name = 'smu.co.task.template'
    _description = 'Co-Curricular Task Brief'
    _order = 'code'

    code = fields.Char(required=True, index=True)
    name = fields.Char(required=True)
    program_id = fields.Many2one('smu.co.program', string='Program', ondelete='restrict')
    # Legacy Engineering specialization field retained so existing IT/CE records keep working.
    track = fields.Selection([('it', 'IT Engineering'), ('ce', 'Communication Engineering')], string='Engineering track')
    when = fields.Char(required=True)
    instructions = fields.Text(required=True)
    evidence_required = fields.Text(required=True)
    pass_rule = fields.Text(required=True)
    safety_required = fields.Boolean()
    active = fields.Boolean(default=True)
    regular_only = fields.Boolean(string='Assignment-specific task definition', default=False, help='Private task details created by Add Task. Reusable Task Briefs remain unchecked.')
    source_brief_id = fields.Many2one('smu.co.task.template', string='Source Task Brief', ondelete='restrict', domain="[('regular_only','=',False)]", help='Reusable Task Brief used as the type/source for a student-specific regular task.')
    _code_unique = models.Constraint('UNIQUE(code)', 'Task code must be unique.')

    @api.constrains('program_id', 'track')
    def _valid_scope(self):
        for record in self:
            if record.program_id and record.program_id.code == 'ENG' and not record.track:
                raise ValidationError('Select the Engineering track for this task (IT Engineering or Communication Engineering).')
            if record.program_id and record.program_id.code != 'ENG' and record.track:
                raise ValidationError('Engineering track can only be used with the Engineering program.')


class Task(models.Model):
    _name = 'smu.co.task'
    _description = 'Student Assessed Task'
    _order = 'due_date,id desc'

    name = fields.Char(compute='_display_name', store=True)
    template_id = fields.Many2one('smu.co.task.template', required=True, ondelete='restrict')
    student_id = fields.Many2one('smu.co.account', required=True, ondelete='restrict', domain="[('role','=','student')]")
    supervisor_id = fields.Many2one('smu.co.account', required=True, ondelete='restrict', domain="[('role','=','supervisor')]")
    assigned_date = fields.Date(default=fields.Date.today, required=True)
    due_date = fields.Date(required=True)
    state = fields.Selection([('assigned', 'Assigned'), ('submitted', 'Submitted'), ('reassessment', 'Reassessment Required'), ('passed', 'Passed'), ('not_passed', 'Not Passed')], default='assigned', required=True)
    submission_ids = fields.One2many('smu.co.submission', 'task_id', string='Evidence submissions')
    technical = fields.Integer(string='Technical quality / 35')
    practical = fields.Integer(string='Practical demonstration / 25')
    evidence_score = fields.Integer(string='Documentation / 15')
    problem_solving = fields.Integer(string='Problem-solving / 15')
    communication = fields.Integer(string='Communication / 10')
    grade = fields.Integer(compute='_compute_grade', store=True)
    level = fields.Selection([('0', 'Not submitted'), ('1', 'Beginning'), ('2', 'Developing'), ('3', 'Competent'), ('4', 'Proficient'), ('5', 'Advanced')], compute='_compute_grade', store=True)
    safety_passed = fields.Boolean(string='Critical safety steps passed')
    pass_rule_met = fields.Boolean(string='Task-specific pass criteria met')
    strength = fields.Text()
    feedback = fields.Text()
    next_target = fields.Text()
    independence = fields.Selection([('minimal', 'Minimal prompting'), ('occasional', 'Occasional prompting'), ('support', 'Repeated support required')])
    contribution = fields.Selection([('clear', 'Individual contribution clear'), ('partial', 'Partly evidenced'), ('unclear', 'Not evidenced')])
    reassessment_date = fields.Date()
    reassessment_used = fields.Boolean(default=False)
    assessor_signed_at = fields.Datetime()

    @api.depends('student_id.name', 'template_id.code')
    def _display_name(self):
        for record in self:
            record.name = '%s — %s' % (record.template_id.code or '', record.student_id.name or '')

    @api.depends('technical', 'practical', 'evidence_score', 'problem_solving', 'communication', 'submission_ids')
    def _compute_grade(self):
        for record in self:
            score = sum((record.technical, record.practical, record.evidence_score, record.problem_solving, record.communication))
            record.grade = score
            record.level = '0' if not record.submission_ids else ('1' if score < 50 else '2' if score < 60 else '3' if score < 80 else '4' if score < 90 else '5')

    @api.constrains('technical', 'practical', 'evidence_score', 'problem_solving', 'communication')
    def _scores(self):
        for record in self:
            for key, limit in [('technical', 35), ('practical', 25), ('evidence_score', 15), ('problem_solving', 15), ('communication', 10)]:
                if not 0 <= record[key] <= limit:
                    raise ValidationError('%s must be 0–%s' % (key, limit))

    @api.constrains('student_id', 'supervisor_id', 'template_id')
    def _scoped(self):
        for record in self:
            if record.student_id.role != 'student' or record.supervisor_id.role != 'supervisor':
                raise ValidationError('Select student and supervisor accounts.')
            if record.supervisor_id not in record.student_id.supervisor_ids:
                raise ValidationError('Supervisor is not assigned to this student.')
            student_program = record.student_id.program_id
            task_program = record.template_id.program_id
            if task_program and task_program != student_program:
                raise ValidationError('Task program does not match the student program.')
            if record.template_id.track:
                if not record.student_id.track:
                    raise ValidationError('This Engineering task requires a student Engineering track before it can be assigned.')
                if record.student_id.track != record.template_id.track:
                    student_track = dict(record.student_id._fields['track'].selection).get(record.student_id.track, record.student_id.track)
                    task_track = dict(record.template_id._fields['track'].selection).get(record.template_id.track, record.template_id.track)
                    raise ValidationError('Track mismatch: the student is in %s, but this task belongs to %s.' % (student_track, task_track))

    @api.onchange('student_id')
    def _onchange_student_scope(self):
        if not self.student_id:
            return {'domain': {'template_id': [('active', '=', True)]}}
        domain = [('active', '=', True)]
        if self.student_id.program_id:
            domain.append(('program_id', '=', self.student_id.program_id.id))
        if self.student_id.track:
            domain += ['|', ('track', '=', False), ('track', '=', self.student_id.track)]
        else:
            domain.append(('track', '=', False))
        return {'domain': {'template_id': domain}}

    def action_assess(self):
        for record in self:
            if record.state not in ('submitted', 'reassessment'):
                raise UserError('Submit evidence before assessment.')
            if not record.feedback:
                raise UserError('Written assessment feedback is required.')
            passed = record.grade >= 60 and record.pass_rule_met and (not record.template_id.safety_required or record.safety_passed)
            record.write({'state': 'passed' if passed else 'not_passed', 'assessor_signed_at': fields.Datetime.now()})

    def action_request_reassessment(self):
        for record in self:
            if record.state != 'not_passed' or record.reassessment_used:
                raise UserError('Only one reassessment is permitted after an unsuccessful assessment.')
            if not record.reassessment_date:
                raise UserError('Provide a reassessment date 2–4 weeks after assessment.')
            days = (record.reassessment_date - fields.Date.today()).days
            if not 14 <= days <= 28:
                raise UserError('Reassessment date must be 2–4 weeks from today.')
            record.write({'state': 'reassessment', 'reassessment_used': True})


class Submission(models.Model):
    _name = 'smu.co.submission'
    _description = 'Student Portfolio Evidence'
    _order = 'submitted_at desc'

    task_id = fields.Many2one('smu.co.task', required=True, ondelete='cascade')
    filename = fields.Char(required=True)
    mime = fields.Char()
    file_data = fields.Binary(attachment=True, required=True)
    note = fields.Text()
    submitted_at = fields.Datetime(default=fields.Datetime.now, required=True)


class Workshop(models.Model):
    _name = 'smu.co.workshop'
    _description = 'Co-Curricular Workshop'
    _order = 'start_at desc, id desc'

    name = fields.Char(required=True)
    program_id = fields.Many2one('smu.co.program', string='Program', ondelete='restrict', help='Leave empty to make the workshop available to every program.')
    description = fields.Text(required=True)
    venue = fields.Char()
    start_at = fields.Datetime(required=True)
    end_at = fields.Datetime(required=True)
    capacity = fields.Integer(default=30)
    evidence_required = fields.Char()
    participant_ids = fields.Many2many('smu.co.account', 'smu_co_workshop_student_rel', 'workshop_id', 'student_id', string='Registered students', domain="[('role','=','student')]")
    active = fields.Boolean(default=True)

    @api.constrains('start_at', 'end_at', 'capacity')
    def _check_workshop(self):
        for record in self:
            if record.start_at and record.end_at and record.end_at <= record.start_at:
                raise ValidationError('Workshop end time must be after the start time.')
            if record.capacity < 1:
                raise ValidationError('Workshop capacity must be at least 1.')
