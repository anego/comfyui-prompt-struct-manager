# ComfyUI Prompt Struct Manager (PSM)

A custom node for ComfyUI to structurally manage prompts. 
Organize prompts and negative prompts in a tree structure (groups), allowing for intuitive reordering via drag-and-drop and toggling enable/disable status.
This project is a port of the [SD WebUI Prompt Struct Manager](https://github.com/anego/sd-webui-prompt-struct-manager) for ComfyUI.

## Key Features

*   **Structured Management**: Manage prompts in a hierarchical structure of groups (folders) and items (tags).
*   **Intuitive Operation**: Reorder and move items via drag-and-drop.
*   **Toggle Enable/Disable**: Switch items or groups ON/OFF with a single click (or Spacebar).
*   **Weight Adjustment**: Adjust prompt weights using sliders, with option to show/hide sliders in settings.
*   **Profiles**: Save snapshots of active states and prompt weights to instantly restore them from a dropdown menu.
*   **Duplicate Detection**: Highlight identical active prompts to avoid redundancy, with customizable alert levels (warning, error, etc.) in settings.
*   **Exclusive Group Selection (Single Mode)**: Enforce single active selection inside specific groups, supporting "Randomize Group" options (turning borders purple when active).
*   **Direct Apply**: Transfer constructed prompts to the ComfyUI node with one click.
*   **Integrated Encoding**: Includes CLIP encoding inputs/outputs, acting as an all-in-one text encoder node.
*   **File Management**: Save, load, duplicate, and rename prompt configurations as YAML files.
*   **Keyboard Navigation**: Full keyboard support including arrow keys for navigation, F2 to edit, Delete to remove, etc.

## Installation

1.  Navigate to your ComfyUI `custom_nodes` directory.
2.  Clone the repository:
    ```bash
    git clone https://github.com/your-repo/comfyui-prompt-struct-manager.git
    ```
3.  Restart ComfyUI.

## Usage

1. Add the `Prompt Struct Manager` node from `advanced/prompt` -> `Prompt Struct Manager` in your ComfyUI workflows.
2. Click the `Prompt Struct Manager (PSM)` button inside the node to open the GUI.
3. (On first launch, you will be prompted to select a directory to save your YAML configurations).
4. Build your prompt, then click `Apply & Close` to inject the generated text back into the node.
5. Connect your CLIP model to the node's input, and connect the output CONDITIONING to your Sampler.

### Keyboard Shortcuts

*   `↑` `↓`: Move focus
*   `→`: Expand group
*   `←`: Collapse group
*   `Space`: Toggle enable/disable
*   `F2`: Start edit mode
*   `Ctrl + Enter`: Confirm Edit
*   `Delete`: Confirm deletion
*   `Insert`: Add new item (Shift+Insert to add group)
*   `Shift + F10`: Show context menu
*   `Ctrl + Shift + Enter`: Apply changes to node and Close

## Documentation for Developers

For more detailed specifications, please refer to the following documents:

*   [Overview (OVERVIEW_en.md)](doc/OVERVIEW_en.md)
*   [Features (FEATURES_en.md)](doc/FEATURES_en.md)
*   [Data Structure (DATA_STRUCTURE_en.md)](doc/DATA_STRUCTURE_en.md)
*   [Developer Guide (DEVELOPMENT_en.md)](doc/DEVELOPMENT_en.md)

## Credits

This project uses the following open source libraries:

*   [Vue.js](https://vuejs.org/) (MIT License)
*   [Vuetify](https://vuetifyjs.com/) (MIT License)
*   [Material Design Icons (@mdi/font)](https://materialdesignicons.com/) (Apache 2.0 License)
*   [Vue.Draggable](https://github.com/SortableJS/Vue.Draggable) (MIT License)
*   [SortableJS](https://github.com/SortableJS/Sortable) (MIT License)
