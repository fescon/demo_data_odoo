# -*- coding: utf-8 -*-
{
    'name': 'German Accounting Demo Data',
    'version': '18.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Demo data for German accounting with SKR04, VAT validation, and comprehensive invoices',
    'description': '''
        This module provides comprehensive demo data for German accounting:
        - 45 Partners (15 German, 15 EU with VAT validation, 15 Third country)
        - 500 Supplier invoices with proper tax handling
        - 500 Customer invoices with proper tax handling
        - 20 Asset entries with depreciation
        - SKR04 chart of accounts integration
        - Proper VAT handling for DE/EU/Third countries
    ''',
    'author': 'Demo Module Creator',
    'website': 'https://www.example.com',
    'depends': ['account', 'l10n_de', 'base_vat'],
    'data': [
        'data/res_partner_data.xml',
        'data/account_move_supplier_data.xml',
        'data/account_move_customer_data.xml',
    ],
    'demo': [],
    'installable': True,
    'auto_install': False,
    'application': False,
    'license': 'LGPL-3',
}