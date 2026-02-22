from .psm_node import PromptStructManagerNode
from . import api  # APIルートの初期化

NODE_CLASS_MAPPINGS = {
    "PromptStructManagerNode": PromptStructManagerNode
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "PromptStructManagerNode": "Prompt Struct Manager"
}

WEB_DIRECTORY = "./web"
__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
