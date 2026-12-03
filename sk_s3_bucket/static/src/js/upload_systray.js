/** @odoo-module **/

import { registry } from "@web/core/registry";
import { Component } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";

// Import the UploadModal component
import { UploadModal } from "./upload_modal";

class UploadSystray extends Component {
    static template = "sk_s3_bucket.UploadSystray";
    static props = {};

    setup() {
        this.dialog = useService("dialog");
    }

    async openUploadModal() {
        this.dialog.add(UploadModal, {});
    }
}

registry.category("systray").add("upload_systray", { Component: UploadSystray });
