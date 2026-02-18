import requests
from .config import LMSTUDIO_API_URL, LMSTUDIO_MODEL
from .utils import validate_language

LANG_MAP = {
    "ru": "Russian",
    "en": "English",
    "de": "German",
    "es": "Spanish",
    "fr": "French",
    "zh": "Chinese",
}

def translate_text(text: str, target_lang: str, retries: int = 2) -> str:
    lang_name = LANG_MAP.get(target_lang, target_lang)

    prompt = f"""
You are a professional translator.

Translate the following text to {lang_name}.

STRICT RULES:
- Output ONLY {lang_name}.
- Do NOT explain anything.
- Do NOT add comments.
- Do NOT include the original text.
- Output only the translation.

TEXT:
{text}
""".strip()

    payload = {
        "model": LMSTUDIO_MODEL,
        "messages": [
            {"role": "system", "content": "You are a strict professional translator."},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.2,
        "stream": False,
    }

    for attempt in range(retries + 1):
        r = requests.post(LMSTUDIO_API_URL, json=payload, timeout=600)
        if r.status_code != 200:
            print("❌ LM Studio error:", r.text)
            return ""

        data = r.json()
        out = data["choices"][0]["message"]["content"].strip()

        if validate_language(out, target_lang):
            return out

        print(f"⚠ Wrong language output (attempt {attempt+1}), retrying...")

    return ""

def translate_file(in_path: str, out_path: str, target_lang: str) -> bool:
    with open(in_path, "r", encoding="utf-8") as f:
        text = f.read()

    translated = translate_text(text, target_lang)
    if not translated:
        return False

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(translated)

    return True
