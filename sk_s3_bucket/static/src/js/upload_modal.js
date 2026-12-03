/** @odoo-module **/

import { Component, useState } from "@odoo/owl";
import { Dialog } from "@web/core/dialog/dialog";
import { rpc } from "@web/core/network/rpc";

export class UploadModal extends Component {
    static template = "sk_s3_bucket.UploadModal";
    static components = { Dialog };
    static props = {
        close: { type: Function },
    };

    setup() {
        this.state = useState({ file: null, url: null, uploading: false, error: false });
    }

    onFileChange(ev) {
        this.state.file = ev.target.files[0];

    }

    arrayBufferToBase64(buffer) {
        let binary = '';
        const bytes = new Uint8Array(buffer);
        const chunkSize = 0x8000; // 32KB chunks
        for (let i = 0; i < bytes.length; i += chunkSize) {
            let chunk = bytes.subarray(i, i + chunkSize);
            binary += String.fromCharCode.apply(null, chunk);
        }
        return btoa(binary);
    }

    async uploadFile() {
        if (!this.state.file) return;
        this.state.uploading = true;
        this.state.error = false;

        const fileData = await this.state.file.arrayBuffer();
        const base64File = this.arrayBufferToBase64(fileData);

        // Call Odoo backend to handle S3 upload
        let data;
        try {
            data = await rpc("/file/upload_to_s3", {
                filename: this.state.file.name,
                content: base64File,
            });
        } catch (error) {
            this.state.uploading = false;
            throw error;
        }

        if (data['file_url']){
            this.state.url = data['file_url'];
            this.state.uploading = false;
        }
        else{
            this.state.error = data['error'];
            this.state.uploading = false;
        }


    }

    copyUrl() {
        navigator.clipboard.writeText(this.state.url);
    }

    closeModal() {
        this.props.close();
    }
}
