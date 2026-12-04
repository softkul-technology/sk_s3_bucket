################################################################################
#
#    Copyright (C) 2026-TODAY Salman Malik
#
#    Author: Softkul Technology
#    Email: softkultechnology@gmail.com
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU Lesser General Public License (LGPL-3)
#    as published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
#    GNU Lesser General Public License for more details.
#
#    You should have received a copy of the GNU Lesser General Public License
#    along with this program. If not, see <https://www.gnu.org/licenses/>.
#
################################################################################



{
    'name': 'AWS S3 Attachment Storage',
    'version': '19.0.1.0.0',
    'category': 'Productivity',
    'summary': "Amazon AWS S3 file upload for Odoo: upload attachments, documents, images "
               "and videos to your S3 bucket and share the public S3 link / URL in one click. "
               "Cloud storage, S3 integration, file sharing, boto3",

    'description': """
AWS S3 Attachment Storage
=========================

Upload any file from Odoo straight to your own Amazon S3 bucket and get a
shareable link in one click.

Key Features
------------
* Upload button in the systray, available from every backend screen.
* Files are uploaded to Amazon S3 on the server side using boto3.
* The public S3 URL of the file is returned and can be copied in one click.
* Bucket name, region and AWS keys configured in General Settings.
* Clear error messages for missing settings and AWS errors.

Required Python Library
-----------------------
* boto3

Supported Odoo Version
----------------------
* Odoo 19

See README.rst or the module description page for full documentation.
""",

    'author': 'Softkul Technology',
    'maintainer': 'Softkul Technology',
    'support': 'softkultechnology@gmail.com',
    'license': 'LGPL-3',

    'depends': [
        'base_setup',
        'web',
    ],

    'data': [
        'views/res_config_settings.xml',
    ],

    'assets': {
        'web.assets_backend': [
            'sk_s3_bucket/static/src/xml/upload_systray.xml',
            'sk_s3_bucket/static/src/xml/upload_modal.xml',
            'sk_s3_bucket/static/src/js/upload_systray.js',
            'sk_s3_bucket/static/src/js/upload_modal.js',
            'sk_s3_bucket/static/src/css/upload_modal.css',
        ],
    },

    'external_dependencies': {
        'python': ['boto3'],
    },

    'images': [
        'static/description/banner.png',
        'static/description/cover.gif',
    ],

    'installable': True,
    'application': False,
    'auto_install': False,
}