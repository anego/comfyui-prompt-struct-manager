import os
import yaml
import shutil
import json
from aiohttp import web
import server
import threading
import tkinter as tk
from tkinter import filedialog

EXTENSION_DIR = os.path.dirname(os.path.realpath(__file__))
DEFAULT_DIR = os.path.join(EXTENSION_DIR, "psm_data")

def get_psm_dir():
    config_path = os.path.join(EXTENSION_DIR, "config.json")
    if os.path.exists(config_path):
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                path = data.get("save_dir")
                if path and path.strip():
                    return path
        except:
            pass
    return DEFAULT_DIR

def open_directory_dialog():
    """Tkinter dialog to pick a directory."""
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    selected_path = filedialog.askdirectory(initialdir=get_psm_dir())
    root.destroy()
    return selected_path

@server.PromptServer.instance.routes.get("/psm/check-path")
async def check_path(request):
    path = request.rel_url.query.get("path", "")
    return web.json_response({"exists": os.path.exists(path) and os.path.isdir(path)})

@server.PromptServer.instance.routes.get("/psm/pick-dir")
async def pick_dir(request):
    # Depending on OS and UI thread constraints, Tkinter might need to be run carefully.
    # Since ComfyUI's server is async, we'll just run it synchronously here. 
    # It might block the event loop temporarily but for a local settings dialog it's usually acceptable.
    selected_path = open_directory_dialog()
    return web.json_response({"path": selected_path if selected_path else None})

@server.PromptServer.instance.routes.get("/psm/get-config")
async def get_config(request):
    config_path = os.path.join(EXTENSION_DIR, "config.json")
    exists = os.path.exists(config_path)
    
    loaded_data = {
        "save_dir": get_psm_dir(), 
        "is_configured": exists, 
        "dev_mode": False
    }
    
    if exists:
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                file_data = json.load(f)
                loaded_data.update(file_data)
        except:
            pass
    return web.json_response(loaded_data)

@server.PromptServer.instance.routes.post("/psm/set-config")
async def set_config(request):
    data = await request.json()
    config_path = os.path.join(EXTENSION_DIR, "config.json")
    current_data = {}
    if os.path.exists(config_path):
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                current_data = json.load(f)
        except:
            pass
    
    current_data.update(data)
    
    try:
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(current_data, f, indent=2)
    except Exception as e:
        print(f"[PSM] Failed to save config.json: {e}")
        return web.json_response({"status": "error", "message": str(e)})
        
    return web.json_response({"status": "success"})

@server.PromptServer.instance.routes.get("/psm/list-files")
async def list_files(request):
    d = get_psm_dir()
    if not os.path.exists(d): 
        return web.json_response({"files": []})
    return web.json_response({"files": sorted([f for f in os.listdir(d) if f.endswith('.yaml')])})

@server.PromptServer.instance.routes.get("/psm/get-prompts")
async def get_prompts(request):
    file = request.rel_url.query.get("file", "")
    path = os.path.join(get_psm_dir(), file)
    if not os.path.exists(path): 
        return web.json_response({"positive": [], "negative": []})
    with open(path, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f) or {"positive": [], "negative": []}
        return web.json_response(data)

@server.PromptServer.instance.routes.post("/psm/save-prompts")
async def save_prompts(request):
    data = await request.json()
    path = os.path.join(get_psm_dir(), data.get("file", ""))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    try:
        with open(path, 'w', encoding='utf-8') as f:
            yaml.dump({
                "positive": data.get("positive", []), 
                "negative": data.get("negative", [])
            }, f, allow_unicode=True, sort_keys=False)
        return web.json_response({"status": "success"})
    except Exception as e: 
        return web.json_response({"status": "error", "message": str(e)})

@server.PromptServer.instance.routes.post("/psm/duplicate-file")
async def duplicate_file(request):
    data = await request.json()
    target_dir = get_psm_dir()
    src_path = os.path.join(target_dir, data.get("src", ""))
    dst_name = data.get("dst", "")
    if not dst_name.endswith('.yaml'): 
        dst_name += '.yaml'
    shutil.copy2(src_path, os.path.join(target_dir, dst_name))
    return web.json_response({"status": "success"})

@server.PromptServer.instance.routes.post("/psm/rename-file")
async def rename_file(request):
    data = await request.json()
    target_dir = get_psm_dir()
    src_path = os.path.join(target_dir, data.get("src", ""))
    dst_name = data.get("dst", "")
    if not dst_name.endswith('.yaml'): 
        dst_name += '.yaml'
    os.rename(src_path, os.path.join(target_dir, dst_name))
    return web.json_response({"status": "success"})

@server.PromptServer.instance.routes.delete("/psm/delete-file")
async def delete_file(request):
    file = request.rel_url.query.get("file", "")
    path = os.path.join(get_psm_dir(), file)
    if os.path.exists(path): 
        os.remove(path)
        return web.json_response({"status": "success"})
    return web.json_response({"status": "error"})

print("[PSM] API routes registered successfully.")
