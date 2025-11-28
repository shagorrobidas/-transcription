# import whisper
# import time

# def advanced_video_to_text(video_path):

#     model = whisper.load_model("medium")
    
#     # More options
#     result = model.transcribe(
#         video_path,
#         language="en",  # Specify language
#         task="transcribe",  # or "translate"
#         fp16=False,  # Set to True if using GPU
#         verbose=True  # Show progress
#     )
    
#     return result["text"]

# start_time = time.time()

# text = advanced_video_to_text("/home/shagor/Desktop/text/videoplayback.mp4")

# end_time = time.time()
# duration = end_time - start_time
# print(duration)

# print(text)

from faster_whisper import WhisperModel
from pydub import AudioSegment
import os


def extract_audio(input_path):
    """
    Convert any video/audio format to WAV for optimal transcription.
    """
    audio = AudioSegment.from_file(input_path)
    wav_path = "temp_audio.wav"
    audio.export(wav_path, format="wav")
    return wav_path


def transcribe_local(input_path):
    # Load Whisper model (best accuracy)
    model = WhisperModel("large-v3", device="cuda", compute_type="int8")

    # Convert to wav
    wav_file = extract_audio(input_path)

    # Transcribe
    segments, info = model.transcribe(wav_file, beam_size=5)

    print(f"Detected Language: {info.language}")
    print("\n--- TRANSCRIPTION START ---\n")

    text = ""
    for seg in segments:
        print(f"[{seg.start:.2f} → {seg.end:.2f}] {seg.text}")
        text += seg.text + " "

    print("\n--- TRANSCRIPTION END ---\n")
    return text


if __name__ == "__main__":
    path = input("Enter audio/video file path: ")
    final_text = transcribe_local(path)

    with open("transcription.txt", "w", encoding="utf-8") as f:
        f.write(final_text)

    print("\nSaved as transcription.txt")

