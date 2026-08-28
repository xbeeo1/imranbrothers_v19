from odoo import models, _
from odoo.exceptions import UserError

class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    def button_cancel(self):
        for order in self:
            bill_exists = bool(order.invoice_ids.filtered(lambda i: i.state != 'cancel'))

            receipts = order.picking_ids.filtered(
                lambda p: p.state != 'cancel' and p.picking_type_id.code == 'incoming'
            )
            receipt_exists = False
            for p in receipts:
                has_done_return = self.env['stock.move'].search_count([
                    ('origin_returned_move_id', 'in', p.move_ids.ids),
                    ('state', '=', 'done'),
                ])
                if not has_done_return:
                    receipt_exists = True

            if bill_exists and receipt_exists:
                raise UserError(_('Bill and receipt exists, First cancel it'))
            if bill_exists:
                raise UserError(_('Bill exists, First cancel it'))
            if receipt_exists:
                raise UserError(_('Receipt exists, First cancel it'))
        return super().button_cancel()