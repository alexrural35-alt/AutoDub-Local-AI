import asyncio
import os
import edge_tts
from .config import EDGE_VOICE_MAP

async def _tts_async(text: str, out_audio: str, voice: str):
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(out_audio)

def tts_file(in_txt: str, out_audio: str, target_lang: str) -> bool:
    if not os.path.exists(in_txt):
        return False

    with open(in_txt, "r", encoding="utf-8") as f:
        text = f.read().strip()

    if len(text) < 3:
        return False

    voice = EDGE_VOICE_MAP.get(target_lang, EDGE_VOICE_MAP["ru"])

    # важно: sync-call через asyncio.run()
    asyncio.run(_tts_async(text, out_audio, voice))
    return os.path.exists(out_audio)
