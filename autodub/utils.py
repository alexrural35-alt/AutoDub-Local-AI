import re
from pathlib import Path

def contains_cyrillic(text: str) -> bool:
    return bool(re.search(r"[А-Яа-яЁё]", text))

def contains_chinese(text: str) -> bool:
    return bool(re.search(r"[\u4e00-\u9fff]", text))

def validate_language(text: str, target_lang: str) -> bool:
    text = text.strip()
    if len(text) < 10:
        return False
    if target_lang == "ru":
        return contains_cyrillic(text)
    if target_lang == "zh":
        return contains_chinese(text)
    return True

def ensure_dir(path: str | Path):
    Path(path).mkdir(parents=True, exist_ok=True)
