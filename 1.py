import os
import platform
import speech_recognition as sr
from pydub import AudioSegment


def extract_audio_from_video(video_path: str, audio_path: str = "audio.wav") -> str:
    """
    Extract audio from a video file and convert to 16kHz WAV format.
    """
    try:
        video = AudioSegment.from_file(video_path)
        audio = video.set_channels(1).set_frame_rate(16000).set_sample_width(2)
        audio.export(audio_path, format="wav")
        return audio_path
    except Exception as e:
        raise RuntimeError(f"Error extracting audio: {e}")


def transcribe_audio(audio_path: str, language: str = "en-US") -> str:
    recognizer = sr.Recognizer()
    audio = AudioSegment.from_wav(audio_path)

    chunk_length_ms = 60000  # 60 seconds
    chunks = [audio[i:i + chunk_length_ms] for i in range(0, len(audio), chunk_length_ms)]

    full_text = []

    for index, chunk in enumerate(chunks):
        chunk_filename = f"chunk_{index}.wav"
        chunk.export(chunk_filename, format="wav")

        print(f"⏳ Transcribing chunk {index + 1}/{len(chunks)}...")

        try:
            with sr.AudioFile(chunk_filename) as source:
                audio_data = recognizer.record(source)
            text = recognizer.recognize_google(audio_data, language=language)
            full_text.append(text)
        except Exception as e:
            print(f"⚠️ Error in chunk {index}: {e}")
            full_text.append("")

        os.remove(chunk_filename)

    return "\n".join(full_text)


def save_transcription(text: str, file_name: str = "transcription.txt") -> str:
    """
    Save the transcription text into a file.
    """
    with open(file_name, "w", encoding="utf-8") as file:
        file.write(text)
    return file_name


def open_file(file_path: str):
    """
    Open a text file in the default system editor.
    Works across Windows, Mac, and Linux.
    """
    system = platform.system()

    try:
        if system == "Windows":
            os.startfile(file_path)
        elif system == "Darwin":  # macOS
            os.system(f"open '{file_path}'")
        else:  # Linux
            os.system(f"xdg-open '{file_path}'")
    except Exception:
        print(f"File saved at: {file_path}")


def main():
    video_path = "/home/shagor/Desktop/text/videoplayback.mp4"

    print("📌 Extracting audio...")
    audio_file = extract_audio_from_video(video_path)

    print("🎤 Transcribing audio...")
    transcription = transcribe_audio(audio_file)

    print("📝 Saving transcription...")
    file_path = save_transcription(transcription)

    print("📂 Opening file...")
    open_file(file_path)

    print("✅ Transcription complete!")


if __name__ == "__main__":
    main()
