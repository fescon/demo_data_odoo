# -*- coding: utf-8 -*-
{
    "name": "German Accounting Demo - Assets and Loans",
    "version": "18.0.1.0.0",
    "category": "Accounting/Localizations",
    "summary": "Creates demo assets and loans using the SKR04 COA.",
    "description": """
        This module provides demo data for the Odoo Enterprise Asset
        and Loan Management applications, specifically for a German company
        using the SKR04 chart of accounts.

        It includes:
        - 20 diverse fixed assets (vehicles, IT, machinery, furniture).
        - 5 loan examples (investment, vehicle financing, short-term credit,
        and a loan to an employee).
    """,
    "author": "Felix Schubert",
    "website": "https://www.braintec.com",
    "depends": [
        "account_asset",
        "l10n_de",
    ],
    "data": [
        "data/account_asset_data.xml",
        "data/account_loan_data.xml",
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
    "license": "LGPL-3",
}
