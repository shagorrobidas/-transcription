import os
import subprocess
from faster_whisper import WhisperModel
import time

VIDEO_PATH = "video.mp4"
AUDIO_PATH = "audio.wav"
OUTPUT_FILE = "transcription.txt"

# ------------ 1. Extract audio fast using ffmpeg -------------
def extract_audio():
    print("🔄 Extracting audio...")
    cmd = [
        "ffmpeg", "-y",
        "-i", VIDEO_PATH,
        "-vn",
        "-ac", "1",
        "-ar", "16000",
        "-f", "wav",
        AUDIO_PATH
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("✅ Audio extracted")

# ------------ 2. Fast Whisper transcription ------------------
def fast_transcribe():
    print("🧠 Loading model (tiny)…")
    model = WhisperModel("tiny", device="cpu", compute_type="int8")

    print("🎧 Transcribing audio…")
    start = time.time()

    segments, _ = model.transcribe(
        AUDIO_PATH,
        beam_size=1,
        best_of=1
        # Remove VAD args for older faster-whisper versions
    )

    full_text = ""
    for seg in segments:
        full_text += seg.text + " "

    end = time.time()
    print(f"⏱️ Completed in {end - start:.2f} seconds")
    return full_text.strip()

# ------------ 3. Save output -----------------
def save_text(text):
    with open(OUTPUT_FILE, "w") as f:
        f.write(text)
    print(f"📄 Saved transcription to {OUTPUT_FILE}")


# =====================================================
# MAIN
# =====================================================
extract_audio()
txt = fast_transcribe()
print(txt)
