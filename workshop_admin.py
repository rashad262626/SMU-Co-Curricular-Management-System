"""Workshop editing and enrollment validation for administration."""
from datetime import datetime
from odoo import models
from odoo.exceptions import ValidationError
from .task_admin import student_id_list, text_value


class WorkshopAdministration(models.Model):
    _inherit = 'smu.co.workshop'

    def _admin_edit_workshop(self, form, selected_students):
        self.ensure_one()
        if form.get('workshop_version') and form['workshop_version'] != str(self.write_date or ''):
            raise ValidationError('This workshop changed while you were editing. Reload the page to review the latest enrollment before saving.')
        ids = student_id_list(selected_students) if selected_students else []
        students = self.env['smu.co.account'].with_context(active_test=False).search([('id', 'in', ids), ('role', '=', 'student')])
        if len(students) != len(ids) or any(not student.active and student not in self.participant_ids for student in students):
            raise ValidationError('Choose valid active students. Previously enrolled inactive students may be retained.')
        program = self.env['smu.co.program'].with_context(active_test=False).browse(int(form.get('program_id') or 0)).exists()
        if form.get('program_id') and not program:
            raise ValidationError('Select a valid program, or All programs.')
        if program:
            mismatch = students.filtered(lambda student: student.program_id != program)
            if mismatch:
                raise ValidationError('These enrolled students do not match the workshop program: %s. Choose All programs or adjust enrollment.' % ', '.join(mismatch.mapped('name')))
        capacity = int(form.get('capacity') or 0)
        if capacity < 1:
            raise ValidationError('Workshop capacity must be at least 1.')
        if len(students) > capacity:
            raise ValidationError('Capacity cannot be lower than the number of enrolled students (%s).' % len(students))
        try:
            start = datetime.fromisoformat(text_value(form, 'start_at', 'Start', required=True, limit=32))
            end = datetime.fromisoformat(text_value(form, 'end_at', 'End', required=True, limit=32))
        except ValueError as error:
            raise ValidationError('Enter valid workshop start and end dates.') from error
        if start.tzinfo or end.tzinfo or end <= start:
            raise ValidationError('Enter valid workshop dates. The end must be after the start.')
        values = {
            'name': text_value(form, 'name', 'Workshop title', required=True, limit=255),
            'description': text_value(form, 'description', 'Description', required=True),
            'venue': text_value(form, 'venue', 'Venue', limit=255),
            'evidence_required': text_value(form, 'evidence_required', 'Evidence required', limit=255),
            'program_id': program.id if program else False, 'capacity': capacity, 'start_at': start, 'end_at': end,
            'active': bool(form.get('active')), 'participant_ids': [(6, 0, ids)],
        }
        with self.env.cr.savepoint():
            self.write(values)
        return True
