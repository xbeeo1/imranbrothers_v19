from odoo import models, _
from odoo.exceptions import UserError

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def action_cancel(self):
        for order in self:
            invoice_exists = bool(order.invoice_ids.filtered(lambda i: i.state != 'cancel'))

            deliveries = order.picking_ids.filtered(
                lambda p: p.state != 'cancel' and p.picking_type_id.code == 'outgoing'
            )
            delivery_exists = False
            for p in deliveries:
                has_done_return = self.env['stock.move'].search_count([
                    ('origin_returned_move_id', 'in', p.move_ids.ids),
                    ('state', '=', 'done'),
                ])
                if not has_done_return:
                    delivery_exists = True

            if invoice_exists and delivery_exists:
                raise UserError(_('Invoice and delivery exists, First cancel it'))
            if invoice_exists:
                raise UserError(_('Invoice exists, First cancel it'))
            if delivery_exists:
                raise UserError(_('Delivery exists, First cancel it'))
        return super().action_cancel()