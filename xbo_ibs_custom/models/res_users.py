from odoo import fields, models


class ResUsers(models.Model):
    _inherit = 'res.users'

    allowed_location_ids = fields.Many2many(
        'stock.location',
        'res_users_stock_location_rel',
        'user_id',
        'location_id',
        string='Allowed Locations',
    )
