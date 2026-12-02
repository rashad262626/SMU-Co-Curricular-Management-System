from odoo import fields, models, api
from odoo.exceptions import ValidationError

SECTIONS = ['dashboard','programs','students','supervisors','tasks','task_briefs','skills','workshops']
KEYS = [(s+'_'+a, s.replace('_',' ').title()+' / '+a.title()) for s in SECTIONS for a in ('view','menu','create','edit') if a in ('view','menu') or (a=='create' and s in ('programs','students','supervisors','tasks','task_briefs','workshops')) or (a=='edit' and s in ('students','tasks','task_briefs','workshops'))] + [('manage_permissions','Manage permissions'),('submit','Submit evidence'),('assess','Record grades'),('reassess','Schedule reassessment'),('register','Register or cancel workshops'),('evidence','Download evidence')]

def defaults(role):
    sections = {'admin': SECTIONS, 'supervisor':['dashboard','students','tasks','skills','workshops'], 'student':['dashboard','tasks','skills','workshops']}[role]
    return {s+'_'+a for s in sections for a in ('view','menu')} | ({k for k,l in KEYS if not k.endswith(('_view','_menu'))} if role=='admin' else {'assess','reassess','evidence'} if role=='supervisor' else {'submit','register','evidence'})

class PermissionGroup(models.Model):
    _name = 'smu.co.permission.group'
    _description = 'CO Portal Permission Group'
    name = fields.Char(required=True)
    role = fields.Selection([('admin','Admin'),('supervisor','Supervisor'),('student','User / Student')], required=True)
    rules = fields.Json(default=lambda self: {})
    builtin = fields.Boolean(default=False)
    @api.constrains('rules')
    def _validate_rules(self):
        for rec in self:
            if not isinstance(rec.rules or {}, dict) or any(k not in dict(KEYS) or type(v) is not bool for k,v in (rec.rules or {}).items()):
                raise ValidationError('Invalid permission rules.')

    perm_dashboard_view = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Dashboard / View', compute='_compute_perm_dashboard_view', inverse='_inverse_perm_dashboard_view', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_dashboard_view(self):
        for rec in self:
            value = (rec.rules or {}).get('dashboard_view')
            rec.perm_dashboard_view = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_dashboard_view(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_dashboard_view in ('allow', 'deny'):
                rules['dashboard_view'] = rec.perm_dashboard_view == 'allow'
            else:
                rules.pop('dashboard_view', None)
            rec.rules = rules

    perm_dashboard_menu = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Dashboard / Menu', compute='_compute_perm_dashboard_menu', inverse='_inverse_perm_dashboard_menu', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_dashboard_menu(self):
        for rec in self:
            value = (rec.rules or {}).get('dashboard_menu')
            rec.perm_dashboard_menu = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_dashboard_menu(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_dashboard_menu in ('allow', 'deny'):
                rules['dashboard_menu'] = rec.perm_dashboard_menu == 'allow'
            else:
                rules.pop('dashboard_menu', None)
            rec.rules = rules

    perm_programs_view = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Programs / View', compute='_compute_perm_programs_view', inverse='_inverse_perm_programs_view', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_programs_view(self):
        for rec in self:
            value = (rec.rules or {}).get('programs_view')
            rec.perm_programs_view = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_programs_view(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_programs_view in ('allow', 'deny'):
                rules['programs_view'] = rec.perm_programs_view == 'allow'
            else:
                rules.pop('programs_view', None)
            rec.rules = rules

    perm_programs_menu = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Programs / Menu', compute='_compute_perm_programs_menu', inverse='_inverse_perm_programs_menu', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_programs_menu(self):
        for rec in self:
            value = (rec.rules or {}).get('programs_menu')
            rec.perm_programs_menu = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_programs_menu(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_programs_menu in ('allow', 'deny'):
                rules['programs_menu'] = rec.perm_programs_menu == 'allow'
            else:
                rules.pop('programs_menu', None)
            rec.rules = rules

    perm_programs_create = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Programs / Create', compute='_compute_perm_programs_create', inverse='_inverse_perm_programs_create', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_programs_create(self):
        for rec in self:
            value = (rec.rules or {}).get('programs_create')
            rec.perm_programs_create = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_programs_create(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_programs_create in ('allow', 'deny'):
                rules['programs_create'] = rec.perm_programs_create == 'allow'
            else:
                rules.pop('programs_create', None)
            rec.rules = rules

    perm_students_view = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Students / View', compute='_compute_perm_students_view', inverse='_inverse_perm_students_view', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_students_view(self):
        for rec in self:
            value = (rec.rules or {}).get('students_view')
            rec.perm_students_view = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_students_view(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_students_view in ('allow', 'deny'):
                rules['students_view'] = rec.perm_students_view == 'allow'
            else:
                rules.pop('students_view', None)
            rec.rules = rules

    perm_students_menu = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Students / Menu', compute='_compute_perm_students_menu', inverse='_inverse_perm_students_menu', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_students_menu(self):
        for rec in self:
            value = (rec.rules or {}).get('students_menu')
            rec.perm_students_menu = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_students_menu(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_students_menu in ('allow', 'deny'):
                rules['students_menu'] = rec.perm_students_menu == 'allow'
            else:
                rules.pop('students_menu', None)
            rec.rules = rules

    perm_students_create = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Students / Create', compute='_compute_perm_students_create', inverse='_inverse_perm_students_create', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_students_create(self):
        for rec in self:
            value = (rec.rules or {}).get('students_create')
            rec.perm_students_create = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_students_create(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_students_create in ('allow', 'deny'):
                rules['students_create'] = rec.perm_students_create == 'allow'
            else:
                rules.pop('students_create', None)
            rec.rules = rules

    perm_students_edit = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Students / Edit', compute='_compute_perm_students_edit', inverse='_inverse_perm_students_edit', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_students_edit(self):
        for rec in self:
            value = (rec.rules or {}).get('students_edit')
            rec.perm_students_edit = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_students_edit(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_students_edit in ('allow', 'deny'):
                rules['students_edit'] = rec.perm_students_edit == 'allow'
            else:
                rules.pop('students_edit', None)
            rec.rules = rules

    perm_supervisors_view = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Supervisors / View', compute='_compute_perm_supervisors_view', inverse='_inverse_perm_supervisors_view', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_supervisors_view(self):
        for rec in self:
            value = (rec.rules or {}).get('supervisors_view')
            rec.perm_supervisors_view = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_supervisors_view(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_supervisors_view in ('allow', 'deny'):
                rules['supervisors_view'] = rec.perm_supervisors_view == 'allow'
            else:
                rules.pop('supervisors_view', None)
            rec.rules = rules

    perm_supervisors_menu = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Supervisors / Menu', compute='_compute_perm_supervisors_menu', inverse='_inverse_perm_supervisors_menu', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_supervisors_menu(self):
        for rec in self:
            value = (rec.rules or {}).get('supervisors_menu')
            rec.perm_supervisors_menu = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_supervisors_menu(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_supervisors_menu in ('allow', 'deny'):
                rules['supervisors_menu'] = rec.perm_supervisors_menu == 'allow'
            else:
                rules.pop('supervisors_menu', None)
            rec.rules = rules

    perm_supervisors_create = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Supervisors / Create', compute='_compute_perm_supervisors_create', inverse='_inverse_perm_supervisors_create', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_supervisors_create(self):
        for rec in self:
            value = (rec.rules or {}).get('supervisors_create')
            rec.perm_supervisors_create = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_supervisors_create(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_supervisors_create in ('allow', 'deny'):
                rules['supervisors_create'] = rec.perm_supervisors_create == 'allow'
            else:
                rules.pop('supervisors_create', None)
            rec.rules = rules

    perm_tasks_view = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Tasks / View', compute='_compute_perm_tasks_view', inverse='_inverse_perm_tasks_view', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_tasks_view(self):
        for rec in self:
            value = (rec.rules or {}).get('tasks_view')
            rec.perm_tasks_view = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_tasks_view(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_tasks_view in ('allow', 'deny'):
                rules['tasks_view'] = rec.perm_tasks_view == 'allow'
            else:
                rules.pop('tasks_view', None)
            rec.rules = rules

    perm_tasks_menu = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Tasks / Menu', compute='_compute_perm_tasks_menu', inverse='_inverse_perm_tasks_menu', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_tasks_menu(self):
        for rec in self:
            value = (rec.rules or {}).get('tasks_menu')
            rec.perm_tasks_menu = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_tasks_menu(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_tasks_menu in ('allow', 'deny'):
                rules['tasks_menu'] = rec.perm_tasks_menu == 'allow'
            else:
                rules.pop('tasks_menu', None)
            rec.rules = rules

    perm_tasks_create = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Tasks / Create', compute='_compute_perm_tasks_create', inverse='_inverse_perm_tasks_create', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_tasks_create(self):
        for rec in self:
            value = (rec.rules or {}).get('tasks_create')
            rec.perm_tasks_create = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_tasks_create(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_tasks_create in ('allow', 'deny'):
                rules['tasks_create'] = rec.perm_tasks_create == 'allow'
            else:
                rules.pop('tasks_create', None)
            rec.rules = rules

    perm_tasks_edit = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Tasks / Edit', compute='_compute_perm_tasks_edit', inverse='_inverse_perm_tasks_edit', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_tasks_edit(self):
        for rec in self:
            value = (rec.rules or {}).get('tasks_edit')
            rec.perm_tasks_edit = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_tasks_edit(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_tasks_edit in ('allow', 'deny'):
                rules['tasks_edit'] = rec.perm_tasks_edit == 'allow'
            else:
                rules.pop('tasks_edit', None)
            rec.rules = rules

    perm_task_briefs_view = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Task Briefs / View', compute='_compute_perm_task_briefs_view', inverse='_inverse_perm_task_briefs_view', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_task_briefs_view(self):
        for rec in self:
            value = (rec.rules or {}).get('task_briefs_view')
            rec.perm_task_briefs_view = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_task_briefs_view(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_task_briefs_view in ('allow', 'deny'):
                rules['task_briefs_view'] = rec.perm_task_briefs_view == 'allow'
            else:
                rules.pop('task_briefs_view', None)
            rec.rules = rules

    perm_task_briefs_menu = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Task Briefs / Menu', compute='_compute_perm_task_briefs_menu', inverse='_inverse_perm_task_briefs_menu', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_task_briefs_menu(self):
        for rec in self:
            value = (rec.rules or {}).get('task_briefs_menu')
            rec.perm_task_briefs_menu = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_task_briefs_menu(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_task_briefs_menu in ('allow', 'deny'):
                rules['task_briefs_menu'] = rec.perm_task_briefs_menu == 'allow'
            else:
                rules.pop('task_briefs_menu', None)
            rec.rules = rules

    perm_task_briefs_create = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Task Briefs / Create', compute='_compute_perm_task_briefs_create', inverse='_inverse_perm_task_briefs_create', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_task_briefs_create(self):
        for rec in self:
            value = (rec.rules or {}).get('task_briefs_create')
            rec.perm_task_briefs_create = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_task_briefs_create(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_task_briefs_create in ('allow', 'deny'):
                rules['task_briefs_create'] = rec.perm_task_briefs_create == 'allow'
            else:
                rules.pop('task_briefs_create', None)
            rec.rules = rules

    perm_task_briefs_edit = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Task Briefs / Edit', compute='_compute_perm_task_briefs_edit', inverse='_inverse_perm_task_briefs_edit', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_task_briefs_edit(self):
        for rec in self:
            value = (rec.rules or {}).get('task_briefs_edit')
            rec.perm_task_briefs_edit = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_task_briefs_edit(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_task_briefs_edit in ('allow', 'deny'):
                rules['task_briefs_edit'] = rec.perm_task_briefs_edit == 'allow'
            else:
                rules.pop('task_briefs_edit', None)
            rec.rules = rules

    perm_skills_view = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Skills / View', compute='_compute_perm_skills_view', inverse='_inverse_perm_skills_view', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_skills_view(self):
        for rec in self:
            value = (rec.rules or {}).get('skills_view')
            rec.perm_skills_view = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_skills_view(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_skills_view in ('allow', 'deny'):
                rules['skills_view'] = rec.perm_skills_view == 'allow'
            else:
                rules.pop('skills_view', None)
            rec.rules = rules

    perm_skills_menu = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Skills / Menu', compute='_compute_perm_skills_menu', inverse='_inverse_perm_skills_menu', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_skills_menu(self):
        for rec in self:
            value = (rec.rules or {}).get('skills_menu')
            rec.perm_skills_menu = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_skills_menu(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_skills_menu in ('allow', 'deny'):
                rules['skills_menu'] = rec.perm_skills_menu == 'allow'
            else:
                rules.pop('skills_menu', None)
            rec.rules = rules

    perm_workshops_view = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Workshops / View', compute='_compute_perm_workshops_view', inverse='_inverse_perm_workshops_view', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_workshops_view(self):
        for rec in self:
            value = (rec.rules or {}).get('workshops_view')
            rec.perm_workshops_view = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_workshops_view(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_workshops_view in ('allow', 'deny'):
                rules['workshops_view'] = rec.perm_workshops_view == 'allow'
            else:
                rules.pop('workshops_view', None)
            rec.rules = rules

    perm_workshops_menu = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Workshops / Menu', compute='_compute_perm_workshops_menu', inverse='_inverse_perm_workshops_menu', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_workshops_menu(self):
        for rec in self:
            value = (rec.rules or {}).get('workshops_menu')
            rec.perm_workshops_menu = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_workshops_menu(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_workshops_menu in ('allow', 'deny'):
                rules['workshops_menu'] = rec.perm_workshops_menu == 'allow'
            else:
                rules.pop('workshops_menu', None)
            rec.rules = rules

    perm_workshops_create = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Workshops / Create', compute='_compute_perm_workshops_create', inverse='_inverse_perm_workshops_create', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_workshops_create(self):
        for rec in self:
            value = (rec.rules or {}).get('workshops_create')
            rec.perm_workshops_create = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_workshops_create(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_workshops_create in ('allow', 'deny'):
                rules['workshops_create'] = rec.perm_workshops_create == 'allow'
            else:
                rules.pop('workshops_create', None)
            rec.rules = rules

    perm_workshops_edit = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Workshops / Edit', compute='_compute_perm_workshops_edit', inverse='_inverse_perm_workshops_edit', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_workshops_edit(self):
        for rec in self:
            value = (rec.rules or {}).get('workshops_edit')
            rec.perm_workshops_edit = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_workshops_edit(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_workshops_edit in ('allow', 'deny'):
                rules['workshops_edit'] = rec.perm_workshops_edit == 'allow'
            else:
                rules.pop('workshops_edit', None)
            rec.rules = rules

    perm_submit = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Submit evidence', compute='_compute_perm_submit', inverse='_inverse_perm_submit', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_submit(self):
        for rec in self:
            value = (rec.rules or {}).get('submit')
            rec.perm_submit = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_submit(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_submit in ('allow', 'deny'):
                rules['submit'] = rec.perm_submit == 'allow'
            else:
                rules.pop('submit', None)
            rec.rules = rules

    perm_assess = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Record grades', compute='_compute_perm_assess', inverse='_inverse_perm_assess', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_assess(self):
        for rec in self:
            value = (rec.rules or {}).get('assess')
            rec.perm_assess = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_assess(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_assess in ('allow', 'deny'):
                rules['assess'] = rec.perm_assess == 'allow'
            else:
                rules.pop('assess', None)
            rec.rules = rules

    perm_reassess = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Schedule reassessment', compute='_compute_perm_reassess', inverse='_inverse_perm_reassess', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_reassess(self):
        for rec in self:
            value = (rec.rules or {}).get('reassess')
            rec.perm_reassess = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_reassess(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_reassess in ('allow', 'deny'):
                rules['reassess'] = rec.perm_reassess == 'allow'
            else:
                rules.pop('reassess', None)
            rec.rules = rules

    perm_register = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Register or cancel workshops', compute='_compute_perm_register', inverse='_inverse_perm_register', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_register(self):
        for rec in self:
            value = (rec.rules or {}).get('register')
            rec.perm_register = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_register(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_register in ('allow', 'deny'):
                rules['register'] = rec.perm_register == 'allow'
            else:
                rules.pop('register', None)
            rec.rules = rules

    perm_evidence = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Download evidence', compute='_compute_perm_evidence', inverse='_inverse_perm_evidence', groups='base.group_system')

    @api.depends('rules')
    def _compute_perm_evidence(self):
        for rec in self:
            value = (rec.rules or {}).get('evidence')
            rec.perm_evidence = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_evidence(self):
        for rec in self:
            rules = dict(rec.rules or {})
            if rec.perm_evidence in ('allow', 'deny'):
                rules['evidence'] = rec.perm_evidence == 'allow'
            else:
                rules.pop('evidence', None)
            rec.rules = rules


class AccountPermissions(models.Model):
    _inherit = 'smu.co.account'
    permission_group_id = fields.Many2one('smu.co.permission.group', ondelete='set null', groups='base.group_system')
    permission_overrides = fields.Json(default=lambda self: {}, groups='base.group_system')
    @api.constrains('permission_group_id','role','permission_overrides')
    def _validate_permissions(self):
        for rec in self:
            if rec.permission_group_id and rec.permission_group_id.role != rec.role:
                raise ValidationError('Permission group must match the account role.')
            if not isinstance(rec.permission_overrides or {}, dict) or any(k not in dict(KEYS) or type(v) is not bool for k,v in (rec.permission_overrides or {}).items()):
                raise ValidationError('Invalid personal permissions.')
    def _permission(self, key):
        self.ensure_one()
        group = self.permission_group_id or self.env.ref('co_smu.permission_'+self.role, raise_if_not_found=False)
        return (self.permission_overrides or {}).get(key, (group.rules or {}).get(key, key in defaults(self.role)) if group else key in defaults(self.role))

    perm_dashboard_view = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Dashboard / View', compute='_compute_perm_dashboard_view', inverse='_inverse_perm_dashboard_view', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_dashboard_view(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('dashboard_view')
            rec.perm_dashboard_view = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_dashboard_view(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_dashboard_view in ('allow', 'deny'):
                rules['dashboard_view'] = rec.perm_dashboard_view == 'allow'
            else:
                rules.pop('dashboard_view', None)
            rec.permission_overrides = rules

    perm_dashboard_menu = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Dashboard / Menu', compute='_compute_perm_dashboard_menu', inverse='_inverse_perm_dashboard_menu', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_dashboard_menu(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('dashboard_menu')
            rec.perm_dashboard_menu = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_dashboard_menu(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_dashboard_menu in ('allow', 'deny'):
                rules['dashboard_menu'] = rec.perm_dashboard_menu == 'allow'
            else:
                rules.pop('dashboard_menu', None)
            rec.permission_overrides = rules

    perm_programs_view = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Programs / View', compute='_compute_perm_programs_view', inverse='_inverse_perm_programs_view', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_programs_view(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('programs_view')
            rec.perm_programs_view = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_programs_view(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_programs_view in ('allow', 'deny'):
                rules['programs_view'] = rec.perm_programs_view == 'allow'
            else:
                rules.pop('programs_view', None)
            rec.permission_overrides = rules

    perm_programs_menu = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Programs / Menu', compute='_compute_perm_programs_menu', inverse='_inverse_perm_programs_menu', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_programs_menu(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('programs_menu')
            rec.perm_programs_menu = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_programs_menu(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_programs_menu in ('allow', 'deny'):
                rules['programs_menu'] = rec.perm_programs_menu == 'allow'
            else:
                rules.pop('programs_menu', None)
            rec.permission_overrides = rules

    perm_programs_create = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Programs / Create', compute='_compute_perm_programs_create', inverse='_inverse_perm_programs_create', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_programs_create(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('programs_create')
            rec.perm_programs_create = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_programs_create(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_programs_create in ('allow', 'deny'):
                rules['programs_create'] = rec.perm_programs_create == 'allow'
            else:
                rules.pop('programs_create', None)
            rec.permission_overrides = rules

    perm_students_view = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Students / View', compute='_compute_perm_students_view', inverse='_inverse_perm_students_view', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_students_view(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('students_view')
            rec.perm_students_view = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_students_view(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_students_view in ('allow', 'deny'):
                rules['students_view'] = rec.perm_students_view == 'allow'
            else:
                rules.pop('students_view', None)
            rec.permission_overrides = rules

    perm_students_menu = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Students / Menu', compute='_compute_perm_students_menu', inverse='_inverse_perm_students_menu', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_students_menu(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('students_menu')
            rec.perm_students_menu = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_students_menu(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_students_menu in ('allow', 'deny'):
                rules['students_menu'] = rec.perm_students_menu == 'allow'
            else:
                rules.pop('students_menu', None)
            rec.permission_overrides = rules

    perm_students_create = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Students / Create', compute='_compute_perm_students_create', inverse='_inverse_perm_students_create', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_students_create(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('students_create')
            rec.perm_students_create = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_students_create(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_students_create in ('allow', 'deny'):
                rules['students_create'] = rec.perm_students_create == 'allow'
            else:
                rules.pop('students_create', None)
            rec.permission_overrides = rules

    perm_students_edit = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Students / Edit', compute='_compute_perm_students_edit', inverse='_inverse_perm_students_edit', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_students_edit(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('students_edit')
            rec.perm_students_edit = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_students_edit(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_students_edit in ('allow', 'deny'):
                rules['students_edit'] = rec.perm_students_edit == 'allow'
            else:
                rules.pop('students_edit', None)
            rec.permission_overrides = rules

    perm_supervisors_view = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Supervisors / View', compute='_compute_perm_supervisors_view', inverse='_inverse_perm_supervisors_view', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_supervisors_view(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('supervisors_view')
            rec.perm_supervisors_view = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_supervisors_view(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_supervisors_view in ('allow', 'deny'):
                rules['supervisors_view'] = rec.perm_supervisors_view == 'allow'
            else:
                rules.pop('supervisors_view', None)
            rec.permission_overrides = rules

    perm_supervisors_menu = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Supervisors / Menu', compute='_compute_perm_supervisors_menu', inverse='_inverse_perm_supervisors_menu', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_supervisors_menu(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('supervisors_menu')
            rec.perm_supervisors_menu = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_supervisors_menu(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_supervisors_menu in ('allow', 'deny'):
                rules['supervisors_menu'] = rec.perm_supervisors_menu == 'allow'
            else:
                rules.pop('supervisors_menu', None)
            rec.permission_overrides = rules

    perm_supervisors_create = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Supervisors / Create', compute='_compute_perm_supervisors_create', inverse='_inverse_perm_supervisors_create', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_supervisors_create(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('supervisors_create')
            rec.perm_supervisors_create = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_supervisors_create(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_supervisors_create in ('allow', 'deny'):
                rules['supervisors_create'] = rec.perm_supervisors_create == 'allow'
            else:
                rules.pop('supervisors_create', None)
            rec.permission_overrides = rules

    perm_tasks_view = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Tasks / View', compute='_compute_perm_tasks_view', inverse='_inverse_perm_tasks_view', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_tasks_view(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('tasks_view')
            rec.perm_tasks_view = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_tasks_view(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_tasks_view in ('allow', 'deny'):
                rules['tasks_view'] = rec.perm_tasks_view == 'allow'
            else:
                rules.pop('tasks_view', None)
            rec.permission_overrides = rules

    perm_tasks_menu = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Tasks / Menu', compute='_compute_perm_tasks_menu', inverse='_inverse_perm_tasks_menu', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_tasks_menu(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('tasks_menu')
            rec.perm_tasks_menu = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_tasks_menu(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_tasks_menu in ('allow', 'deny'):
                rules['tasks_menu'] = rec.perm_tasks_menu == 'allow'
            else:
                rules.pop('tasks_menu', None)
            rec.permission_overrides = rules

    perm_tasks_create = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Tasks / Create', compute='_compute_perm_tasks_create', inverse='_inverse_perm_tasks_create', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_tasks_create(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('tasks_create')
            rec.perm_tasks_create = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_tasks_create(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_tasks_create in ('allow', 'deny'):
                rules['tasks_create'] = rec.perm_tasks_create == 'allow'
            else:
                rules.pop('tasks_create', None)
            rec.permission_overrides = rules

    perm_tasks_edit = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Tasks / Edit', compute='_compute_perm_tasks_edit', inverse='_inverse_perm_tasks_edit', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_tasks_edit(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('tasks_edit')
            rec.perm_tasks_edit = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_tasks_edit(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_tasks_edit in ('allow', 'deny'):
                rules['tasks_edit'] = rec.perm_tasks_edit == 'allow'
            else:
                rules.pop('tasks_edit', None)
            rec.permission_overrides = rules

    perm_task_briefs_view = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Task Briefs / View', compute='_compute_perm_task_briefs_view', inverse='_inverse_perm_task_briefs_view', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_task_briefs_view(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('task_briefs_view')
            rec.perm_task_briefs_view = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_task_briefs_view(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_task_briefs_view in ('allow', 'deny'):
                rules['task_briefs_view'] = rec.perm_task_briefs_view == 'allow'
            else:
                rules.pop('task_briefs_view', None)
            rec.permission_overrides = rules

    perm_task_briefs_menu = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Task Briefs / Menu', compute='_compute_perm_task_briefs_menu', inverse='_inverse_perm_task_briefs_menu', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_task_briefs_menu(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('task_briefs_menu')
            rec.perm_task_briefs_menu = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_task_briefs_menu(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_task_briefs_menu in ('allow', 'deny'):
                rules['task_briefs_menu'] = rec.perm_task_briefs_menu == 'allow'
            else:
                rules.pop('task_briefs_menu', None)
            rec.permission_overrides = rules

    perm_task_briefs_create = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Task Briefs / Create', compute='_compute_perm_task_briefs_create', inverse='_inverse_perm_task_briefs_create', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_task_briefs_create(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('task_briefs_create')
            rec.perm_task_briefs_create = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_task_briefs_create(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_task_briefs_create in ('allow', 'deny'):
                rules['task_briefs_create'] = rec.perm_task_briefs_create == 'allow'
            else:
                rules.pop('task_briefs_create', None)
            rec.permission_overrides = rules

    perm_task_briefs_edit = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Task Briefs / Edit', compute='_compute_perm_task_briefs_edit', inverse='_inverse_perm_task_briefs_edit', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_task_briefs_edit(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('task_briefs_edit')
            rec.perm_task_briefs_edit = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_task_briefs_edit(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_task_briefs_edit in ('allow', 'deny'):
                rules['task_briefs_edit'] = rec.perm_task_briefs_edit == 'allow'
            else:
                rules.pop('task_briefs_edit', None)
            rec.permission_overrides = rules

    perm_skills_view = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Skills / View', compute='_compute_perm_skills_view', inverse='_inverse_perm_skills_view', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_skills_view(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('skills_view')
            rec.perm_skills_view = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_skills_view(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_skills_view in ('allow', 'deny'):
                rules['skills_view'] = rec.perm_skills_view == 'allow'
            else:
                rules.pop('skills_view', None)
            rec.permission_overrides = rules

    perm_skills_menu = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Skills / Menu', compute='_compute_perm_skills_menu', inverse='_inverse_perm_skills_menu', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_skills_menu(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('skills_menu')
            rec.perm_skills_menu = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_skills_menu(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_skills_menu in ('allow', 'deny'):
                rules['skills_menu'] = rec.perm_skills_menu == 'allow'
            else:
                rules.pop('skills_menu', None)
            rec.permission_overrides = rules

    perm_workshops_view = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Workshops / View', compute='_compute_perm_workshops_view', inverse='_inverse_perm_workshops_view', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_workshops_view(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('workshops_view')
            rec.perm_workshops_view = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_workshops_view(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_workshops_view in ('allow', 'deny'):
                rules['workshops_view'] = rec.perm_workshops_view == 'allow'
            else:
                rules.pop('workshops_view', None)
            rec.permission_overrides = rules

    perm_workshops_menu = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Workshops / Menu', compute='_compute_perm_workshops_menu', inverse='_inverse_perm_workshops_menu', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_workshops_menu(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('workshops_menu')
            rec.perm_workshops_menu = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_workshops_menu(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_workshops_menu in ('allow', 'deny'):
                rules['workshops_menu'] = rec.perm_workshops_menu == 'allow'
            else:
                rules.pop('workshops_menu', None)
            rec.permission_overrides = rules

    perm_workshops_create = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Workshops / Create', compute='_compute_perm_workshops_create', inverse='_inverse_perm_workshops_create', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_workshops_create(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('workshops_create')
            rec.perm_workshops_create = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_workshops_create(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_workshops_create in ('allow', 'deny'):
                rules['workshops_create'] = rec.perm_workshops_create == 'allow'
            else:
                rules.pop('workshops_create', None)
            rec.permission_overrides = rules

    perm_workshops_edit = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Workshops / Edit', compute='_compute_perm_workshops_edit', inverse='_inverse_perm_workshops_edit', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_workshops_edit(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('workshops_edit')
            rec.perm_workshops_edit = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_workshops_edit(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_workshops_edit in ('allow', 'deny'):
                rules['workshops_edit'] = rec.perm_workshops_edit == 'allow'
            else:
                rules.pop('workshops_edit', None)
            rec.permission_overrides = rules

    perm_submit = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Submit evidence', compute='_compute_perm_submit', inverse='_inverse_perm_submit', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_submit(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('submit')
            rec.perm_submit = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_submit(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_submit in ('allow', 'deny'):
                rules['submit'] = rec.perm_submit == 'allow'
            else:
                rules.pop('submit', None)
            rec.permission_overrides = rules

    perm_assess = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Record grades', compute='_compute_perm_assess', inverse='_inverse_perm_assess', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_assess(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('assess')
            rec.perm_assess = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_assess(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_assess in ('allow', 'deny'):
                rules['assess'] = rec.perm_assess == 'allow'
            else:
                rules.pop('assess', None)
            rec.permission_overrides = rules

    perm_reassess = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Schedule reassessment', compute='_compute_perm_reassess', inverse='_inverse_perm_reassess', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_reassess(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('reassess')
            rec.perm_reassess = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_reassess(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_reassess in ('allow', 'deny'):
                rules['reassess'] = rec.perm_reassess == 'allow'
            else:
                rules.pop('reassess', None)
            rec.permission_overrides = rules

    perm_register = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Register or cancel workshops', compute='_compute_perm_register', inverse='_inverse_perm_register', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_register(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('register')
            rec.perm_register = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_register(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_register in ('allow', 'deny'):
                rules['register'] = rec.perm_register == 'allow'
            else:
                rules.pop('register', None)
            rec.permission_overrides = rules

    perm_evidence = fields.Selection([('inherit', 'Inherit'), ('allow', 'Allow'), ('deny', 'Deny')], string='Download evidence', compute='_compute_perm_evidence', inverse='_inverse_perm_evidence', groups='base.group_system')

    @api.depends('permission_overrides')
    def _compute_perm_evidence(self):
        for rec in self:
            value = (rec.permission_overrides or {}).get('evidence')
            rec.perm_evidence = 'inherit' if value is None else 'allow' if value else 'deny'

    def _inverse_perm_evidence(self):
        for rec in self:
            rules = dict(rec.permission_overrides or {})
            if rec.perm_evidence in ('allow', 'deny'):
                rules['evidence'] = rec.perm_evidence == 'allow'
            else:
                rules.pop('evidence', None)
            rec.permission_overrides = rules

