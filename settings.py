from odoo import api, fields, models
from odoo.exceptions import AccessError


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    smu_co_show_app = fields.Boolean(string='Show SMU CO in Odoo apps', default=True)

    @api.model
    def get_values(self):
        values = super().get_values()
        values['smu_co_show_app'] = self.env.ref('co_smu.menu_root').sudo().active
        return values

    def set_values(self):
        super().set_values()
        if not self.env.user.has_group('base.group_system'):
            raise AccessError('Only Odoo system administrators may change SMU CO settings.')
        menu = self.env.ref('co_smu.menu_root').sudo()
        if menu.active != self.smu_co_show_app:
            menu.write({'active': self.smu_co_show_app})
