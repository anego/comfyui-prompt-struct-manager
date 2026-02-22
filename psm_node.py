class PromptStructManagerNode:
    """
    Prompt Struct Manager (PSM) UIを呼び出すためのカスタムノード。
    UIで編集したプロンプトを文字列およびCONDITIONINGとして出力します。
    """
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "clip": ("CLIP", ),
                # 状態保存およびウィジェット表示用のテキストフィールド
                "positive": ("STRING", {"multiline": True, "dynamicPrompts": False}),
                "negative": ("STRING", {"multiline": True, "dynamicPrompts": False}),
            },
            "hidden": {"unique_id": "UNIQUE_ID"}
        }

    RETURN_TYPES = ("STRING", "STRING", "CONDITIONING", "CONDITIONING")
    RETURN_NAMES = ("positive_text", "negative_text", "positive_cond", "negative_cond")
    FUNCTION = "process"
    CATEGORY = "advanced/prompt"

    def process(self, clip, positive, negative, unique_id=None):
        # 1. Encode Positive
        tokens_p = clip.tokenize(positive)
        cond_p, pooled_p = clip.encode_from_tokens(tokens_p, return_pooled=True)
        positive_cond = [[cond_p, {"pooled_output": pooled_p}]]
        
        # 2. Encode Negative
        tokens_n = clip.tokenize(negative)
        cond_n, pooled_n = clip.encode_from_tokens(tokens_n, return_pooled=True)
        negative_cond = [[cond_n, {"pooled_output": pooled_n}]]

        return (positive, negative, positive_cond, negative_cond)
