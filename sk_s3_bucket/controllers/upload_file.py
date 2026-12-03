import base64
import logging

from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)

try:
    import boto3
except ImportError:  # pragma: no cover - checked by external_dependencies
    boto3 = None
    _logger.warning("The 'boto3' Python library is required by the sk_s3_bucket module.")


class UploadController(http.Controller):

    def get_s3_config_values(self):
        ir_default = request.env['ir.default'].sudo()
        s3_access_key = ir_default._get('res.config.settings', 's3_access_key')
        s3_secret_key = ir_default._get('res.config.settings', 's3_secret_key')
        s3_bucket_name = ir_default._get('res.config.settings', 's3_bucket_name')
        s3_bucket_region = ir_default._get('res.config.settings', 's3_bucket_region')

        if not all([s3_access_key, s3_secret_key, s3_bucket_name, s3_bucket_region]):
            return ()

        return (s3_access_key, s3_secret_key, s3_bucket_name, s3_bucket_region)

    @http.route('/file/upload_to_s3', type='jsonrpc', auth='user')
    def upload_to_s3(self, filename, content):
        if boto3 is None:
            return {'file_url': False, 'error': "The 'boto3' Python library is not installed on the server."}

        config_values = self.get_s3_config_values()
        if not config_values:
            return {'file_url': False, 'error': 'S3 Connection is failed. Please check your s3 creds in Configuration settings!'}
        access_key, secret_key, bucket_name, region_name = config_values

        # Decode file
        file_content = base64.b64decode(content)

        try:
            # Connect to S3
            s3 = boto3.client(
                's3',
                aws_access_key_id=access_key,
                aws_secret_access_key=secret_key,
                region_name=region_name,
            )
            s3.put_object(Bucket=bucket_name, Key=filename, Body=file_content, ACL="public-read")
        except Exception as e:
            return {'file_url': False, 'error': f"{e}. Please check your AWS s3 creds in Configuration settings!"}

        file_url = f"https://{bucket_name}.s3.amazonaws.com/{filename}"
        return {'file_url': file_url, 'error': ''}
