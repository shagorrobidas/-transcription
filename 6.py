import sys
import os

try:
    import moviepy.editor as mp
    print("✅ MoviePy imported successfully")
except ImportError as e:
    print(f"❌ MoviePy import error: {e}")
    print("Please install with: pip install moviepy[complete]")
    sys.exit(1)

try:
    import speech_recognition as sr
    print("✅ SpeechRecognition imported successfully")
except ImportError as e:
    print(f"❌ SpeechRecognition import error: {e}")
    print("Please install with: pip install speechrecognition")
    sys.exit(1)

def extract_audio_from_video(video_path, audio_output_path=None):
    """
    Extract audio from video file using MoviePy
    """
    try:
        # Load video file
        video = mp.VideoFileClip(video_path)
        
        # Extract audio
        audio = video.audio
        
        # Set output path
        if audio_output_path is None:
            audio_output_path = os.path.splitext(video_path)[0] + ".wav"
        
        # Write audio file
        audio.write_audiofile(audio_output_path)
        
        # Close the clips
        audio.close()
        video.close()
        
        print(f"✅ Audio extracted to: {audio_output_path}")
        return audio_output_path
        
    except Exception as e:
        print(f"❌ Error extracting audio: {e}")
        return None

def convert_speech_to_text(audio_path):
    """
    Convert speech to text using SpeechRecognition
    """
    try:
        recognizer = sr.Recognizer()
        
        with sr.AudioFile(audio_path) as source:
            # Adjust for ambient noise
            recognizer.adjust_for_ambient_noise(source)
            # Record the audio
            audio_data = recognizer.record(source)
            
        # Convert to text
        text = recognizer.recognize_google(audio_data)
        return text
        
    except sr.UnknownValueError:
        print("❌ Google Speech Recognition could not understand audio")
        return None
    except sr.RequestError as e:
        print(f"❌ Could not request results from Google Speech Recognition: {e}")
        return None
    except Exception as e:
        print(f"❌ Error in speech recognition: {e}")
        return None

def video_to_text(video_path):
    """
    Main function to convert video to text
    """
    print(f"🎥 Processing video: {video_path}")
    
    # Step 1: Extract audio
    audio_path = extract_audio_from_video(video_path)
    if not audio_path:
        return None
    
    # Step 2: Convert to text
    print("🗣️  Converting speech to text...")
    text = convert_speech_to_text(audio_path)
    
    # Clean up temporary audio file
    if os.path.exists(audio_path):
        os.remove(audio_path)
        print(f"✅ Temporary audio file removed: {audio_path}")
    
    return text

# Example usage
if __name__ == "__main__":
    video_file = "/home/shagor/Desktop/text/videoplayback.mp4"  # Change to your video file
    
    if not os.path.exists(video_file):
        print(f"❌ Video file not found: {video_file}")
        print("Please make sure the video file exists in the current directory")
    else:
        result = video_to_text(video_file)
        if result:
            print("\n" + "="*50)
            print("📝 EXTRACTED TEXT:")
            print("="*50)
            print(result)
            print("="*50)
        else:
            print("❌ Failed to extract text from video")