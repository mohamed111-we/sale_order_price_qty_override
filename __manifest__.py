# -*- coding: utf-8 -*-
{
    'name': "Sale Order Extra Fields",
    'version': '19.0.1.0',
    'summary': "Add custom quantity and price fields to Sale Order Line",
    'description': """
        This module adds two new fields (quantity and price) to sale.order.line
        to allow custom tracking of quantities and prices.
    """,
    'author': "Your Name",
    'website': "http://www.yourcompany.com",
    'category': 'Sales',
    'depends': ['sale_management'],
    'data': [
        'views/sale_order_line_views.xml',
    ],
    'demo': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
