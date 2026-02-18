from faster_whisper import WhisperModel
import av

def has_audio(video_path: str) -> bool:
    try:
        container = av.open(video_path)
        return any(s.type == "audio" for s in container.streams)
    except:
        return False

def transcribe_to_file(video_path: str, out_txt: str, model: WhisperModel) -> bool:
    if not has_audio(video_path):
        print(f"❌ No audio stream: {video_path}")
        return False

    try:
        segments, _ = model.transcribe(video_path)
    except Exception as e:
        print(f"⚠ Whisper error: {e}")
        return False

    with open(out_txt, "w", encoding="utf-8") as f:
        for seg in segments:
            f.write(seg.text.strip() + "\n")
    return True
