# -*- coding: utf-8 -*-
from odoo import api, fields, models


class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    quantity_custom = fields.Float(
        string="Custom Quantity",
        digits='Product Unit of Measure',
        default=0.0,
    )
    price_custom = fields.Float(
        string="Custom Price",
        digits='Product Price',
        default=0.0,
    )


    @api.onchange('quantity_custom', 'price_custom')
    def _onchange_custom_fields(self):
        if self.quantity_custom > 0 or self.price_custom > 0:
            self.product_uom_qty = 0.0
            self.price_unit = 0.0

    @api.onchange('product_uom_qty', 'price_unit', 'product_id')
    def _onchange_standard_fields(self):
        if self.product_uom_qty > 0 or self.price_unit > 0:
            self.quantity_custom = 0.0
            self.price_custom = 0.0


    def _prepare_base_line_for_taxes_computation(self):
        """Override to inject custom qty/price before tax computation."""
        self.ensure_one()
        base_line = super()._prepare_base_line_for_taxes_computation()

        qty = self.quantity_custom or self.product_uom_qty
        price = self.price_custom or self.price_unit

        gross = price * qty
        discount_value = gross * (self.discount or 0.0) / 100.0

        base_line.update({
            'quantity': qty,
            'price_unit': price,
            'price_subtotal_before_discount': gross,
            'discount_value': discount_value,
        })
        return base_line


    @api.depends(
        'quantity_custom', 'price_custom',
        'product_uom_qty', 'price_unit',
        'discount', 'tax_ids',
        'order_id.currency_id', 'order_id.company_id',
        'order_id.date_order', 'order_id.pricelist_id',
        'order_id.fiscal_position_id',
    )
    def _compute_amount(self):
        super()._compute_amount()
