# 🎬 AutoDub Local AI – Community Edition

Local AI-powered video translation & dubbing pipeline for private educational and corporate content.

---

## Why this project?

I was looking for a reliable, fully local video translation tool for Windows that:

- works offline
- supports GPU acceleration
- translates full video files
- generates natural voice dubbing
- does not rely on cloud APIs
- does not lock features behind subscriptions

I couldn't find a clean, production-ready solution that worked well on Windows.

So I built one.

---

## 🚀 What it does

AutoDub Local AI processes local `.mp4` files and performs:

1. 🎙 Speech-to-text transcription (Whisper via `faster-whisper`)
2. 🌍 Translation using a local LLM (LM Studio)
3. 🔊 Voice synthesis (Edge TTS)
4. 🎬 Video merging (FFmpeg)
5. 🔁 Batch processing of all videos inside `input/`

Everything runs locally.

No cloud dependencies.
No API keys required.

---

## 📂 Project Structure

