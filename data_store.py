import json
import os

DATA_FILE = "extracted_text.json"

def save_ocr_text(text, image_path=None):
    data = {
        "image_path": image_path,
        "ocr_text": text
    }

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def load_ocr_text():
    if not os.path.exists(DATA_FILE):
        return None

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)
