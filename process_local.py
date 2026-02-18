from pathlib import Path
from faster_whisper import WhisperModel

from autodub.utils import ensure_dir
from autodub.transcribe import transcribe_to_file
from autodub.translate_lmstudio import translate_file
from autodub.tts_edge import tts_file
from autodub.merge_ffmpeg import merge_video_audio
from autodub.config import DEFAULT_TARGET_LANG

INPUT_DIR = Path("input")
OUTPUT_DIR = Path("output")
TEMP_DIR = Path("temp")

def main(target_lang: str = DEFAULT_TARGET_LANG):
    ensure_dir(INPUT_DIR)
    ensure_dir(OUTPUT_DIR)
    ensure_dir(TEMP_DIR)

    videos = sorted([p for p in INPUT_DIR.iterdir() if p.suffix.lower() == ".mp4"])
    if not videos:
        print("❌ No .mp4 files in input/")
        return

    # Whisper model init once
    model = WhisperModel("large-v3", device="cuda", compute_type="float16")

    for idx, video in enumerate(videos, start=1):
        base = video.stem

        transcript_en = TEMP_DIR / f"{base}_en.txt"
        transcript_tr = TEMP_DIR / f"{base}_{target_lang}.txt"
        audio_tr = TEMP_DIR / f"{base}_{target_lang}.mp3"
        out_video = OUTPUT_DIR / f"{base}_translated.mp4"

        print(f"\n=== {idx}/{len(videos)}: {video.name} ===")

        ok = transcribe_to_file(str(video), str(transcript_en), model)
        if not ok:
            print("⏭ Skipping (transcribe failed)")
            continue

        ok = translate_file(str(transcript_en), str(transcript_tr), target_lang)
        if not ok:
            print("⏭ Skipping (translate failed)")
            continue

        ok = tts_file(str(transcript_tr), str(audio_tr), target_lang)
        if not ok:
            print("⏭ Skipping (tts failed)")
            continue

        ok = merge_video_audio(str(video), str(audio_tr), str(out_video))
        if not ok:
            print("⏭ Skipping (merge failed)")
            continue

        print(f"✅ Done: {out_video}")

    print("\n🎉 Finished.")

if __name__ == "__main__":
    main()
