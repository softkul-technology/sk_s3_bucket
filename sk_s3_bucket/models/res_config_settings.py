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


from odoo import fields, models

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'


    s3_access_key = fields.Char(string="S3 Access Key")
    s3_secret_key = fields.Char(string="S3 Secret Key")
    s3_bucket_name = fields.Char(string="Bucket Name")
    s3_bucket_region = fields.Char(string="Bucket Region")


    def get_values(self):
        res = super().get_values()
        ir_default = self.env['ir.default'].sudo()
        res.update(
            s3_access_key=ir_default._get('res.config.settings','s3_access_key'),
            s3_secret_key=ir_default._get('res.config.settings','s3_secret_key'),
            s3_bucket_name=ir_default._get('res.config.settings','s3_bucket_name'),
            s3_bucket_region=ir_default._get('res.config.settings','s3_bucket_region'),
        )
        return res

    def set_values(self):
        res = super().set_values()
        ir_default = self.env['ir.default'].sudo()
        ir_default.set('res.config.settings','s3_access_key',self.s3_access_key or '')
        ir_default.set('res.config.settings','s3_secret_key',self.s3_secret_key or '')
        ir_default.set('res.config.settings','s3_bucket_name',self.s3_bucket_name or '')
        ir_default.set('res.config.settings','s3_bucket_region',self.s3_bucket_region or '')