import os
import platform
from pydub import AudioSegment
from faster_whisper import WhisperModel
import time


def extract_audio_from_video(video_path: str, audio_path: str = "audio.wav") -> str:
    """
    Extract audio from video and convert to WAV 16kHz mono
    """
    try:
        print("🔄 Extracting audio...")
        video = AudioSegment.from_file(video_path)
        audio = video.set_channels(1).set_frame_rate(16000).set_sample_width(2)
        audio.export(audio_path, format="wav")
        return audio_path
    except Exception as e:
        raise RuntimeError(f"Error extracting audio: {e}")


def transcribe_audio_local(audio_path: str, model_size="small") -> str:
    """
    Transcribe audio using local Faster-Whisper.
    """
    try:
        print("⚡ Loading Whisper model...")
        model = WhisperModel(model_size, device="cpu", compute_type="int8")

        print("🎤 Transcribing audio (this is fast)...")
        segments, info = model.transcribe(audio_path)

        final_text = ""
        for segment in segments:
            final_text += segment.text + "\n"

        return final_text.strip()

    except Exception as e:
        raise RuntimeError(f"Whisper transcription error: {e}")


def open_file(file_path: str):
    """
    Open text file in OS default editor.
    """
    system = platform.system()
    try:
        if system == "Windows":
            os.startfile(file_path)
        elif system == "Darwin":
            os.system(f"open '{file_path}'")
        else:
            os.system(f"xdg-open '{file_path}'")
    except Exception:
        print(f"File saved at: {file_path}")


def main():
    start_time = time.time()

    video_path = "/home/shagor/Desktop/text/videoplayback.mp4"

    audio_file = extract_audio_from_video(video_path)
    print(audio_file)
    transcription = transcribe_audio_local(audio_file)
    print(transcription)
    end_time = time.time()
    duration = start_time - end_time
    print(duration)

    print("✅ Transcription Complete (FAST!)")


if __name__ == "__main__":
    main()
