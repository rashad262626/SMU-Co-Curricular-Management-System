"""Portal appearance, managed only through the Odoo administration app."""

import base64
import binascii
import hashlib
import io
import re

from PIL import Image, UnidentifiedImageError

from odoo import api, fields, models
from odoo.exceptions import ValidationError


COLOR_DEFAULTS = {
    'primary_color': '#1B63D9',
    'primary_hover_color': '#1557C0',
    'login_background_color': '#173F92',
    'login_background_end_color': '#07183D',
    'login_panel_color': '#FFFFFF',
    'login_text_color': '#FFFFFF',
    'menu_background_color': '#142F70',
    'menu_background_end_color': '#07183D',
    'menu_text_color': '#EEF4FF',
    'menu_active_color': '#2E72EA',
    'menu_active_text_color': '#FFFFFF',
    'page_background_color': '#F7F9FC',
}


def normalize_hex(value):
    """Accept HEX only, so saved colors cannot introduce CSS or HTML."""
    color = value.strip().upper() if isinstance(value, str) else ''
    if re.fullmatch(r'#[0-9A-F]{3}', color):
        color = '#' + ''.join(character * 2 for character in color[1:])
    if not re.fullmatch(r'#[0-9A-F]{6}', color):
        raise ValidationError('Enter a HEX color code, for example #0029E9 or #FFFFFF.')
    return color


def normalize_logo(value):
    """Store a bounded PNG, including transparency, for the public logo route."""
    if not value:
        return False
    try:
        encoded = value.encode('ascii') if isinstance(value, str) else value
        if len(encoded) > 7 * 1024 * 1024:
            raise ValidationError('Upload a logo smaller than 5 MB.')
        data = base64.b64decode(encoded, validate=True)
        if len(data) > 5 * 1024 * 1024:
            raise ValidationError('Upload a logo smaller than 5 MB.')
        with Image.open(io.BytesIO(data)) as image:
            if image.format not in ('PNG', 'JPEG', 'WEBP', 'GIF'):
                raise ValidationError('Upload a PNG, JPG, WebP or GIF logo.')
            if image.width * image.height > 40_000_000:
                raise ValidationError('Logo dimensions are too large. Use an image below 40 megapixels.')
            image.seek(0)
            image.thumbnail((1600, 1600))
            output = io.BytesIO()
            image.convert('RGBA').save(output, format='PNG')
        return base64.b64encode(output.getvalue())
    except (ValueError, TypeError, UnicodeError, binascii.Error, OSError,
            UnidentifiedImageError, Image.DecompressionBombError) as error:
        raise ValidationError('The logo could not be read. Upload a valid PNG, JPG, WebP or GIF image.') from error


class PortalBranding(models.Model):
    _name = 'smu.co.branding'
    _description = 'SMU Portal Logo and Colors'

    name = fields.Char(default='Portal Logo & Colors', required=True)
    logo = fields.Image(
        string='Portal logo', max_width=1600, max_height=1600,
        attachment=False, copy=False,
        help='Shown on the login page and in every portal menu. PNG, JPG, WebP or GIF; up to 5 MB. Remove it to use the original SMU crest.',
    )
    primary_color = fields.Char(string='Primary / button color', required=True, default=COLOR_DEFAULTS['primary_color'])
    primary_hover_color = fields.Char(string='Button hover / accent color', required=True, default=COLOR_DEFAULTS['primary_hover_color'])
    login_background_color = fields.Char(string='Login background color', required=True, default=COLOR_DEFAULTS['login_background_color'])
    login_background_end_color = fields.Char(string='Login gradient end color', required=True, default=COLOR_DEFAULTS['login_background_end_color'])
    login_panel_color = fields.Char(string='Login form background color', required=True, default=COLOR_DEFAULTS['login_panel_color'])
    login_text_color = fields.Char(string='Login banner text color', required=True, default=COLOR_DEFAULTS['login_text_color'])
    menu_background_color = fields.Char(string='Side / right menu color', required=True, default=COLOR_DEFAULTS['menu_background_color'])
    menu_background_end_color = fields.Char(string='Menu gradient end color', required=True, default=COLOR_DEFAULTS['menu_background_end_color'])
    menu_text_color = fields.Char(string='Menu text color', required=True, default=COLOR_DEFAULTS['menu_text_color'])
    menu_active_color = fields.Char(string='Active menu item color', required=True, default=COLOR_DEFAULTS['menu_active_color'])
    menu_active_text_color = fields.Char(string='Active menu text color', required=True, default=COLOR_DEFAULTS['menu_active_text_color'])
    page_background_color = fields.Char(string='Portal page background color', required=True, default=COLOR_DEFAULTS['page_background_color'])
    color_preview = fields.Html(string='Color preview', compute='_compute_color_preview', sanitize=True)

    @api.model
    def _prepare_branding_values(self, vals):
        result = dict(vals)
        for key in COLOR_DEFAULTS.keys() & result.keys():
            result[key] = normalize_hex(result[key])
        if 'logo' in result:
            result['logo'] = normalize_logo(result['logo'])
        return result

    @api.model_create_multi
    def create(self, vals_list):
        return super().create([self._prepare_branding_values(vals) for vals in vals_list])

    def write(self, vals):
        return super().write(self._prepare_branding_values(vals))

    @api.constrains(*COLOR_DEFAULTS)
    def _check_colors(self):
        for record in self:
            for key in COLOR_DEFAULTS:
                normalize_hex(record[key])

    @api.depends(*COLOR_DEFAULTS)
    def _compute_color_preview(self):
        for record in self:
            colors = {}
            for key, default in COLOR_DEFAULTS.items():
                try:
                    colors[key] = normalize_hex(record[key])
                except ValidationError:
                    colors[key] = default
            record.color_preview = (
                '<div style="display:flex;flex-wrap:wrap;gap:12px">'
                '<div style="padding:20px;border-radius:12px;min-width:220px;background:linear-gradient(135deg,{login_background_color},{login_background_end_color});color:{login_text_color}">'
                '<b>Login background</b><p style="margin:8px 0 0">{login_background_color}</p></div>'
                '<div style="padding:20px;border-radius:12px;min-width:220px;background:linear-gradient(135deg,{menu_background_color},{menu_background_end_color});color:{menu_text_color}">'
                '<b>Side / right menu</b><p style="margin:8px 0 12px">{menu_background_color}</p>'
                '<div style="padding:8px 12px;border-radius:7px;background:{menu_active_color};color:{menu_active_text_color}">Active menu item</div></div>'
                '<div style="padding:20px;border:1px solid #DEE2E6;border-radius:12px;min-width:220px;background:{page_background_color}">'
                '<b style="color:#27324A">Primary color</b><p style="margin:8px 0 12px;color:#27324A">{primary_color}</p>'
                '<div style="padding:8px 12px;border-radius:7px;background:{primary_color};color:#FFFFFF">Portal button</div></div></div>'
            ).format(**colors)

    @api.model
    def _portal_record(self):
        # The seeded record is noupdate: upgrading never resets saved appearance.
        return self.env.ref('co_smu.portal_branding', raise_if_not_found=False)

    @api.model
    def _public_theme_values(self):
        record = self._portal_record()
        values = {}
        for key, default in COLOR_DEFAULTS.items():
            try:
                values[key] = normalize_hex(record[key] if record else default)
            except ValidationError:
                values[key] = default
        logo = record.with_context(bin_size=False).logo if record else False
        values['has_logo'] = bool(logo)
        values['logo_version'] = hashlib.sha256(logo.encode() if isinstance(logo, str) else logo).hexdigest()[:16] if logo else ''
        return values

    @api.model
    def _public_logo_bytes(self):
        record = self._portal_record()
        logo = record.with_context(bin_size=False).logo if record else False
        return base64.b64decode(logo) if logo else None

    def action_reset_colors(self):
        self.ensure_one()
        self.write(dict(COLOR_DEFAULTS))
        return {'type': 'ir.actions.client', 'tag': 'reload'}
