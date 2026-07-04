import os
import yaml
import shutil
import json
import urllib.parse
from aiohttp import web
import server
import threading
import tkinter as tk
from tkinter import filedialog
from .psm import config, storage

EXTENSION_DIR = os.path.dirname(os.path.realpath(__file__))

# Tkinter dialog
def open_directory_dialog():
    """Tkinter dialog to pick a directory."""
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    try:
        initial = str(config.get_psm_dir())
    except:
        initial = os.path.join(EXTENSION_DIR, "psm_data")
    selected_path = filedialog.askdirectory(initialdir=initial)
    root.destroy()
    return selected_path

@server.PromptServer.instance.routes.get("/psm/check-path")
async def check_path(request):
    try:
        path = request.rel_url.query.get("path", "")
        if not path:
            return web.json_response({"exists": False})
        return web.json_response({"exists": os.path.exists(path) and os.path.isdir(path)})
    except Exception as e:
        print(f"[PSM ERROR] check-path failed: {e}")
        return web.json_response({"exists": False})

@server.PromptServer.instance.routes.get("/psm/pick-dir")
async def pick_dir(request):
    try:
        selected_path = open_directory_dialog()
        return web.json_response({"path": selected_path if selected_path else None})
    except Exception as e:
        print(f"[PSM ERROR] pick-dir failed: {e}")
        return web.json_response({"path": None})

@server.PromptServer.instance.routes.get("/psm/get-config")
async def get_config(request):
    try:
        loaded_data = config.get_config_data()
        return web.json_response(loaded_data)
    except Exception as e:
        print(f"[PSM ERROR] get-config failed: {e}")
        return web.json_response({"save_dir": "", "is_configured": False, "dev_mode": False})

@server.PromptServer.instance.routes.post("/psm/set-config")
async def set_config(request):
    try:
        data = await request.json()
        if not isinstance(data, dict):
            return web.json_response({"status": "error", "message": "Invalid JSON body"})
        result = config.set_config_data(data)
        return web.json_response(result)
    except Exception as e:
        print(f"[PSM ERROR] set-config failed: {e}")
        return web.json_response({"status": "error", "message": str(e)})

@server.PromptServer.instance.routes.get("/psm/list-files")
async def list_files(request):
    try:
        files = storage.list_yaml_files()
        return web.json_response({"files": files})
    except Exception as e:
        print(f"[PSM ERROR] list-files failed: {e}")
        return web.json_response({"files": []})

@server.PromptServer.instance.routes.get("/psm/get-prompts")
async def get_prompts(request):
    try:
        raw_file = request.rel_url.query.get("file", "")
        if not raw_file:
            return web.json_response({"positive": [], "negative": [], "profiles": []})
        decoded_file = urllib.parse.unquote(raw_file)
        data = storage.get_prompts_data(decoded_file)
        return web.json_response(data)
    except Exception as e:
        print(f"[PSM ERROR] get-prompts failed: {e}")
        return web.json_response({"positive": [], "negative": [], "profiles": []})

@server.PromptServer.instance.routes.post("/psm/save-prompts")
async def save_prompts(request):
    try:
        data = await request.json()
        if not isinstance(data, dict):
            return web.json_response({"status": "error", "message": "Invalid JSON body"})
        
        file_name = data.get("file", "")
        if not file_name:
            return web.json_response({"status": "error", "message": "Invalid file name"})
            
        decoded_file = urllib.parse.unquote(file_name)
        positive_list = data.get("positive", [])
        negative_list = data.get("negative", [])
        profiles_list = data.get("profiles", [])
        
        result = storage.save_prompts_data(
            decoded_file,
            positive_list if isinstance(positive_list, list) else [],
            negative_list if isinstance(negative_list, list) else [],
            profiles_list if isinstance(profiles_list, list) else []
        )
        return web.json_response(result)
    except Exception as e:
        print(f"[PSM ERROR] save-prompts failed: {e}")
        return web.json_response({"status": "error", "message": str(e)})

@server.PromptServer.instance.routes.post("/psm/duplicate-file")
async def duplicate_file(request):
    try:
        data = await request.json()
        if not isinstance(data, dict):
            return web.json_response({"status": "error", "message": "Invalid JSON body"})
            
        src = data.get("src", "")
        dst = data.get("dst", "")
        if not src or not dst:
            return web.json_response({"status": "error", "message": "src or dst name is missing"})
            
        decoded_src = urllib.parse.unquote(src)
        decoded_dst = urllib.parse.unquote(dst)
        
        result = storage.duplicate_yaml_file(decoded_src, decoded_dst)
        return web.json_response(result)
    except Exception as e:
        print(f"[PSM ERROR] duplicate-file failed: {e}")
        return web.json_response({"status": "error", "message": str(e)})

@server.PromptServer.instance.routes.post("/psm/rename-file")
async def rename_file(request):
    try:
        data = await request.json()
        if not isinstance(data, dict):
            return web.json_response({"status": "error", "message": "Invalid JSON body"})
            
        src = data.get("src", "")
        dst = data.get("dst", "")
        if not src or not dst:
            return web.json_response({"status": "error", "message": "src or dst name is missing"})
            
        decoded_src = urllib.parse.unquote(src)
        decoded_dst = urllib.parse.unquote(dst)
        
        result = storage.rename_yaml_file(decoded_src, decoded_dst)
        return web.json_response(result)
    except Exception as e:
        print(f"[PSM ERROR] rename-file failed: {e}")
        return web.json_response({"status": "error", "message": str(e)})

@server.PromptServer.instance.routes.delete("/psm/delete-file")
async def delete_file(request):
    try:
        raw_file = request.rel_url.query.get("file", "")
        if not raw_file:
            return web.json_response({"status": "error", "message": "file parameter is missing"})
            
        decoded_file = urllib.parse.unquote(raw_file)
        result = storage.delete_yaml_file(decoded_file)
        return web.json_response(result)
    except Exception as e:
        print(f"[PSM ERROR] delete-file failed: {e}")
        return web.json_response({"status": "error", "message": str(e)})

print("[PSM] API routes registered successfully.")
