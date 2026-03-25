{
    'name': 'Dot PlayStation Base',
    'version': '19.0.1.0.0',
    'summary': 'Base module for Dot PlayStation management system',
    'description': """
        Dot PlayStation Base
        ====================
        Core configuration, menus, security groups, and base partner/settings extensions
        for the Dot PlayStation project.
    """,
    'author': 'Mohamed Osama',
    'website': 'https://yourwebsite.com',
    'category': 'Services',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'contacts',
        'mail',
    ],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/res_partner_views.xml',
        'views/res_config_settings_views.xml',
        'views/menu_views.xml',
    ],
    'installable': True,
    'application': True,
}