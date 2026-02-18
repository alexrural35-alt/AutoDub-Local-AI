import subprocess
import shutil
import os

def ffmpeg_exists() -> bool:
    return shutil.which("ffmpeg") is not None

def merge_video_audio(input_video: str, new_audio: str, output_video: str) -> bool:
    if not ffmpeg_exists():
        print("❌ ffmpeg not found in PATH")
        return False

    if not os.path.exists(input_video) or not os.path.exists(new_audio):
        return False

    cmd = [
        "ffmpeg", "-y",
        "-i", input_video,
        "-i", new_audio,
        "-c:v", "copy",
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-shortest",
        output_video
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return os.path.exists(output_video)
