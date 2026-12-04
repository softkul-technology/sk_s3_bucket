==========================
AWS S3 Attachment Storage
==========================

:Technical name: ``sk_s3_bucket``
:Version: 19.0.1.0.0
:License: LGPL-3
:Author: Softkul Technology

Upload any file from Odoo straight to your own Amazon S3 bucket and get a
shareable link in one click.

.. contents:: Table of contents
   :local:

Overview
========

The module adds an **upload button to the Odoo systray** (the top-right menu
bar). Clicking it opens an **Upload Attachment** dialog: pick a file, click
**Upload**, and Odoo sends the file to the configured S3 bucket on the server
side. The dialog then shows the file's public URL with a **Copy URL** button.

AWS credentials are stored in Odoo settings and are never sent to the browser.

Requirements
============

* Odoo 19.0 (Community or Enterprise)
* Python library ``boto3`` on the Odoo server
* An AWS S3 bucket and an IAM user access key
* Outbound internet access from the Odoo server to Amazon S3

Installation
============

1. Install boto3 in the Python environment that runs Odoo::

       pip install boto3

2. Copy the ``sk_s3_bucket`` folder into one of your addons paths.
3. Restart Odoo.
4. Enable developer mode, open **Apps** and click **Update Apps List**.
5. Search for **AWS S3 Attachment Storage** and click **Activate**.

Preparing the S3 bucket
=======================

Files are uploaded with the ``public-read`` ACL so the returned link opens
without signing in to AWS. New buckets block ACLs by default, so:

1. Note the bucket **name** and **region code** (for example ``eu-central-1``).
2. **Permissions > Object Ownership**: choose *ACLs enabled* with
   *Bucket owner preferred*.
3. **Permissions > Block public access**: turn off the two options that block
   access granted through ACLs.
4. Create an IAM user for Odoo with this policy (replace the bucket name),
   then create an access key for it::

      {
        "Version": "2012-10-17",
        "Statement": [
          {
            "Effect": "Allow",
            "Action": ["s3:PutObject", "s3:PutObjectAcl"],
            "Resource": "arn:aws:s3:::my-company-bucket/*"
          }
        ]
      }

.. warning::

   Every uploaded file can be read by anyone who has its link. Do not upload
   confidential documents to a public bucket.

Configuration
=============

Go to **Settings > General Settings > S3 Bucket Configuration** (below
*Users*) and fill in:

=============== ======================================= =====================
Field           Description                             Example
=============== ======================================= =====================
Bucket Name     Exact name of the S3 bucket             ``my-company-bucket``
Bucket Region   AWS region code of the bucket           ``eu-central-1``
Access Key      Access key ID of the IAM user           ``AKIA...``
Secret Key      Secret access key of the IAM user       (hidden)
=============== ======================================= =====================

Click **Save**.

Usage
=====

1. Click the **upload icon** in the systray.
2. In the **Upload Attachment** dialog, click **Choose File** and select a file.
3. Click **Upload**.
4. When the upload succeeds, click **Copy URL** and paste the link anywhere:
   chatter, notes, emails, descriptions or website content.

Good to know
============

* Files are stored in the bucket root under their original file name. A file
  with the same name **replaces** the previous one.
* Uploaded files are not created as Odoo attachments, and existing attachments
  are not moved to S3; the module returns a link only.
* Settings are global for the database (shared by all companies).
* Any logged-in user can use the uploader.

Troubleshooting
===============

* **"S3 Connection is failed. Please check your s3 creds..."**: one or more
  settings are empty. Fill in all four fields and save.
* **"The 'boto3' Python library is not installed..."**: run
  ``pip install boto3`` in Odoo's Python environment and restart Odoo.
* **AccessControlListNotSupported**: enable ACLs on the bucket (Object
  Ownership).
* **AccessDenied**: check the IAM policy (``s3:PutObject`` and
  ``s3:PutObjectAcl``) and the Block public access settings.
* **InvalidAccessKeyId / SignatureDoesNotMatch**: the keys are wrong; copy
  them again from IAM.
* **NoSuchBucket**: check the bucket name.
* **Link shows "Access Denied"**: public access is still blocked on the bucket
  or account.
* **Connection or timeout errors**: the Odoo server cannot reach AWS; check
  firewall, proxy and the region code.

Technical details
=================

* Controller route: ``/file/upload_to_s3`` (``type='jsonrpc'``,
  ``auth='user'``)
* Settings are stored with ``ir.default`` on ``res.config.settings``:
  ``s3_access_key``, ``s3_secret_key``, ``s3_bucket_name``,
  ``s3_bucket_region``
* Frontend: OWL components ``sk_s3_bucket.UploadSystray`` (systray registry
  entry ``upload_systray``) and ``sk_s3_bucket.UploadModal``
* Dependencies: ``base_setup``, ``web``; Python: ``boto3``

Support
=======

* **Name:** Softkul Technology
* **Email:** softkultechnology@gmail.com
* **LinkedIn:** https://www.linkedin.com/in/salman-malik-a7a532159
