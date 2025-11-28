from faster_whisper import WhisperModel
import time

start_time = time.time()

# Run on GPU if you have one (much faster), otherwise CPU
model = WhisperModel(
    "large-v3-turbo",          # or "large-v3" for slightly better accuracy
    device="cuda" if __import__("torch").cuda.is_available() else "cpu",
    compute_type="float16"     # use "int8" on CPU for even more speed
)

video_path = "/home/shagor/Desktop/text/videoplayback.mp4"  # works with mp4, mov, wav, etc.

segments, info = model.transcribe(
    video_path,
    beam_size=5,
    vad_filter=True,           # removes silence → faster
    word_timestamps=True
)

print(f"Detected language: {info.language} (prob: {info.language_probability:.2f})")
print(f"Transcription took {time.time() - start_time:.2f} seconds\n")

with open("transcript.txt", "w", encoding="utf-8") as f:
    for segment in segments:
        text = segment.text
        print(f"[{segment.start:.2f}s → {segment.end:.2f}s] {text}")
        f.write(f"{text.strip()}\n")