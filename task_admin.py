"""Atomic task creation and administration of individual assignments."""

import uuid

from odoo import api, fields, models
from odoo.exceptions import ValidationError


SCORES = [('technical', 'Technical quality', 35), ('practical', 'Practical demonstration', 25),
          ('evidence_score', 'Documentation / evidence', 15), ('problem_solving', 'Problem solving', 15),
          ('communication', 'Communication', 10)]
STATES = [('assigned', 'Assigned'), ('submitted', 'Submitted'), ('reassessment', 'Reassessment required'),
          ('passed', 'Passed'), ('not_passed', 'Not passed')]
INDEPENDENCE = [('minimal', 'Minimal prompting'), ('occasional', 'Occasional prompting'), ('support', 'Repeated support required')]
CONTRIBUTION = [('clear', 'Individual contribution clear'), ('partial', 'Partly evidenced'), ('unclear', 'Not evidenced')]


def student_id_list(values):
    try:
        ids = list(dict.fromkeys(int(value) for value in values))
    except (TypeError, ValueError) as error:
        raise ValidationError('Select valid students from the dropdown.') from error
    if not ids or any(value <= 0 for value in ids):
        raise ValidationError('Select at least one student.')
    if len(ids) > 1000:
        raise ValidationError('Select up to 1,000 students in one assignment.')
    return ids


def text_value(form, key, label, required=False, limit=20000):
    value = form.get(key) or ''
    if not isinstance(value, str):
        raise ValidationError('Enter a valid %s.' % label)
    value = value.strip()
    if required and not value:
        raise ValidationError('%s is required.' % label)
    if len(value) > limit:
        raise ValidationError('%s must be at most %s characters.' % (label, limit))
    return value


class TaskAdministration(models.Model):
    _inherit = 'smu.co.task'

    @api.model
    def _admin_template_values(self, form):
        program = self.env['smu.co.program'].with_context(active_test=False).browse(int(form.get('program_id') or 0)).exists()
        if not program:
            raise ValidationError('Select a program for the task.')
        track = form.get('track') or False
        if program.code == 'ENG' and track not in ('it', 'ce'):
            raise ValidationError('Select the Engineering track for the task.')
        if program.code != 'ENG':
            track = False
        source = self.env['smu.co.task.template'].with_context(active_test=False).browse(int(form.get('source_brief_id') or 0)).exists()
        if form.get('source_brief_id') and (not source or source.regular_only):
            raise ValidationError('Select a valid reusable Task Brief, or choose Create a new task.')
        code = text_value(form, 'code', 'Task code', limit=80).upper()
        return {
            'code': code or self._admin_new_code(source.code if source else program.code),
            'name': text_value(form, 'name', 'Task title', required=True, limit=255),
            'program_id': program.id, 'track': track,
            'when': text_value(form, 'when', 'When / stage', required=True, limit=255),
            'instructions': text_value(form, 'instructions', 'Instructions', required=True),
            'evidence_required': text_value(form, 'evidence_required', 'Evidence required', required=True),
            'pass_rule': text_value(form, 'pass_rule', 'Pass criteria', required=True),
            'safety_required': bool(form.get('safety_required')),
            'source_brief_id': source.id if source else False,
        }

    @api.model
    def _admin_new_code(self, prefix):
        return '%s-A%s' % ((prefix or 'TASK')[:60], uuid.uuid4().hex[:12].upper())

    @api.model
    def _admin_check_code(self, code, exclude_id=None):
        domain = [('code', '=', code)]
        if exclude_id:
            domain.append(('id', '!=', exclude_id))
        if self.env['smu.co.task.template'].with_context(active_test=False).search_count(domain):
            raise ValidationError('Task code %s already exists. Enter another code, or leave it blank to generate one.' % code)

    @api.model
    def _admin_assignment_values(self, form, current=None):
        supervisor = self.env['smu.co.account'].with_context(active_test=False).browse(int(form.get('supervisor_id') or 0)).exists()
        if not supervisor or supervisor.role != 'supervisor' or (not supervisor.active and (not current or supervisor != current.supervisor_id)):
            raise ValidationError('Select an active supervisor.')
        assigned = fields.Date.to_date(form.get('assigned_date'))
        due = fields.Date.to_date(form.get('due_date'))
        if not assigned or not due:
            raise ValidationError('Assigned date and due date are required.')
        if due < assigned:
            raise ValidationError('The due date cannot be before the assigned date.')
        return {'supervisor_id': supervisor.id, 'assigned_date': assigned, 'due_date': due}

    @api.model
    def _admin_validate_scope(self, students, values):
        incompatible = students.filtered(lambda student:
            student.program_id.id != values['program_id'] or
            (values['track'] and student.track != values['track']))
        if incompatible:
            raise ValidationError('These students do not match the task program / track: %s. Change the task scope or remove them.' % ', '.join(incompatible.mapped('name')))

    @api.model
    def _admin_link_supervisor(self, students, supervisor_id):
        for student in students:
            if supervisor_id not in student.supervisor_ids.ids:
                student.write({'supervisor_ids': [(4, supervisor_id)]})

    @api.model
    def _admin_create_task_batch(self, form, raw_student_ids):
        ids = student_id_list(raw_student_ids)
        students = self.env['smu.co.account'].search([('id', 'in', ids), ('role', '=', 'student'), ('active', '=', True)])
        if len(students) != len(ids):
            raise ValidationError('One or more selected students are unavailable. Select active student accounts.')
        template_values = self._admin_template_values(form)
        assignment_values = self._admin_assignment_values(form)
        self._admin_validate_scope(students, template_values)
        self._admin_check_code(template_values['code'])
        template_values['regular_only'] = not bool(form.get('save_as_brief'))
        # The brief, supervisor links and every assignment either all succeed
        # or all roll back. An invalid recipient cannot cause a partial batch.
        with self.env.cr.savepoint():
            template = self.env['smu.co.task.template'].create(template_values)
            self._admin_link_supervisor(students, assignment_values['supervisor_id'])
            return self.create([dict(assignment_values, template_id=template.id, student_id=student.id) for student in students])

    def _admin_edit_assignment(self, form, evidence_updates=(), new_evidence=None):
        self.ensure_one()
        template_values = self._admin_template_values(form)
        assignment_values = self._admin_assignment_values(form, current=self)
        student = self.env['smu.co.account'].with_context(active_test=False).browse(int(form.get('student_id') or 0)).exists()
        if not student or student.role != 'student' or (not student.active and student != self.student_id):
            raise ValidationError('Select an active student.')
        self._admin_validate_scope(student, template_values)
        state = form.get('state')
        if state not in dict(STATES):
            raise ValidationError('Select a valid task status.')
        scores = {}
        for key, label, maximum in SCORES:
            try:
                score = int(form.get(key) or 0)
            except (TypeError, ValueError) as error:
                raise ValidationError('%s must be a whole number.' % label) from error
            if not 0 <= score <= maximum:
                raise ValidationError('%s must be between 0 and %s.' % (label, maximum))
            scores[key] = score
        for key, choices in [('independence', INDEPENDENCE), ('contribution', CONTRIBUTION)]:
            value = form.get(key) or False
            if value and value not in dict(choices):
                raise ValidationError('Select a valid %s value.' % key)
            assignment_values[key] = value
        assignment_values.update(scores)
        assignment_values.update({
            'student_id': student.id, 'state': state,
            'pass_rule_met': bool(form.get('pass_rule_met')), 'safety_passed': bool(form.get('safety_passed')),
            'strength': text_value(form, 'strength', 'Strength'),
            'feedback': text_value(form, 'feedback', 'Feedback'),
            'next_target': text_value(form, 'next_target', 'Next development target'),
            'reassessment_date': fields.Date.to_date(form.get('reassessment_date')) or False,
            'reassessment_used': bool(form.get('reassessment_used')) or state == 'reassessment',
        })
        if state == 'reassessment' and not assignment_values['reassessment_date']:
            raise ValidationError('Enter a reassessment date for a reassessment task.')
        if state in ('submitted', 'passed', 'not_passed') and not (self.submission_ids or new_evidence):
            raise ValidationError('Upload evidence before setting the task to submitted or assessed.')
        if state in ('passed', 'not_passed'):
            if not assignment_values['feedback']:
                raise ValidationError('Written feedback is required for an assessed task.')
            passed = sum(scores.values()) >= 60 and assignment_values['pass_rule_met'] and (not template_values['safety_required'] or assignment_values['safety_passed'])
            if (state == 'passed') != passed:
                raise ValidationError('The selected result does not match the scores, pass criteria and safety checks.')
            assignment_values['assessor_signed_at'] = fields.Datetime.now()
        else:
            assignment_values['assessor_signed_at'] = False
        for submission_id, values in evidence_updates:
            if submission_id not in self.submission_ids.ids:
                raise ValidationError('Evidence does not belong to this task.')
            if not set(values).issubset({'filename', 'note', 'mime', 'file_data'}):
                raise ValidationError('Invalid evidence changes.')
        template = self.template_id
        clone = not template.regular_only or self.search_count([('template_id', '=', template.id)]) > 1
        if clone and template_values['code'] == template.code:
            template_values['code'] = self._admin_new_code(template.code)
        self._admin_check_code(template_values['code'], exclude_id=None if clone else template.id)
        template_values['regular_only'] = True
        with self.env.cr.savepoint():
            if clone:
                template = template.copy(template_values)
            else:
                template.write(template_values)
            self._admin_link_supervisor(student, assignment_values['supervisor_id'])
            assignment_values['template_id'] = template.id
            self.write(assignment_values)
            for submission_id, values in evidence_updates:
                self.submission_ids.filtered(lambda submission: submission.id == submission_id).write(values)
            if new_evidence:
                values = {key: new_evidence[key] for key in ('filename', 'mime', 'file_data', 'note') if key in new_evidence}
                self.env['smu.co.submission'].create(dict(values, task_id=self.id))
        return True

    @api.model
    def _admin_edit_brief(self, brief, form):
        values = self._admin_template_values(form)
        values.pop('source_brief_id', None)
        values['active'] = bool(form.get('active'))
        self._admin_check_code(values['code'], exclude_id=brief.id)
        assignments = self.search([('template_id', '=', brief.id)])
        self._admin_validate_scope(assignments.mapped('student_id'), values)
        with self.env.cr.savepoint():
            brief.write(values)
        return True
