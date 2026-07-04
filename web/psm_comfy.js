import { app } from "../../scripts/app.js";

function getExtensionPath() {
    return "/extensions/comfyui-prompt-struct-manager";
}

// 1. JSロード (Vite Built File)
const script = document.createElement("script");
script.src = `${getExtensionPath()}/dist/index.js`;
script.type = "module";
document.head.appendChild(script);

// 2. 起動ボタン用スタイル
const style = document.createElement("style");
style.innerHTML = `
    .psm-python-row-container { margin-top: 8px !important; }
    .psm-btn-python-native {
        color: #ffffff !important; font-weight: bold !important;
        border: 1px solid #ff5722 !important; background: #2b2b2b !important;
        min-height: 42px !important; transition: all 0.2s ease !important;
        cursor: pointer;
        padding: 8px;
        border-radius: 4px;
        width: 100%;
        margin-top: 4px;
    }
    .psm-btn-python-native:hover {
        background: #3a3a3a !important; box-shadow: 0 0 10px rgba(255, 87, 34, 0.4) !important;
    }
    .psm-btn-python-native::before { content: "📂 "; color: #ff5722; }
`;
document.head.appendChild(style);

let activePsmNode = null;

app.registerExtension({
    name: "comfyui-prompt-struct-manager.PromptStructManager",
    async beforeRegisterNodeDef(nodeType, nodeData, app) {
        if (nodeData.name === "PromptStructManagerNode") {
            const onNodeCreated = nodeType.prototype.onNodeCreated;
            nodeType.prototype.onNodeCreated = function () {
                if (onNodeCreated) {
                    onNodeCreated.apply(this, arguments);
                }

                const node = this;
                
                // Add a button widget to open PSM
                const widget = this.addWidget("button", "Prompt Struct Manager (PSM)", "open", () => {
                    activePsmNode = node;
                    window.dispatchEvent(new CustomEvent('psm-toggle'));
                }, {
                    serialize: false // don't save the button state
                });

                // Move the button to the top (index 0) so it appears above positive prompt textarea
                if (this.widgets) {
                    const idx = this.widgets.indexOf(widget);
                    if (idx > -1) {
                        this.widgets.splice(idx, 1);
                        this.widgets.unshift(widget);
                    }
                }
            };
        }
    }
});

// PSMからプロンプトが適用された時の処理
window.addEventListener('psm-apply', (e) => {
    if (!activePsmNode) return;
    const posStr = e.detail.positive;
    const negStr = e.detail.negative;

    // ノードの対応するウィジェットの値を更新
    const posWidget = activePsmNode.widgets.find(w => w.name === "positive");
    const negWidget = activePsmNode.widgets.find(w => w.name === "negative");

    if (posWidget) posWidget.value = posStr;
    if (negWidget) negWidget.value = negStr;

    // UIの更新を通知
    app.graph.setDirtyCanvas(true);
});

// PSMからGenerateが呼ばれた時
window.addEventListener('psm-generate', (e) => {
    document.getElementById('queue-button')?.click();
});
