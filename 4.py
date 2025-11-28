from youtube_transcript_api import YouTubeTranscriptApi
import re
import os
import platform

def extract_video_id(url: str) -> str:
    """
    Extract YouTube video ID from a URL.
    """
    patterns = [
        r"youtube\.com/watch\?v=([0-9A-Za-z_-]{11})",
        r"youtu\.be/([0-9A-Za-z_-]{11})",
        r"youtube\.com/embed/([0-9A-Za-z_-]{11})",
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    raise ValueError("Invalid YouTube URL")

def get_transcript_from_url(url: str) -> str:
    """
    Fetch transcript from YouTube URL using YouTubeTranscriptApi v1.x.
    """
    video_id = extract_video_id(url)
    ytt_api = YouTubeTranscriptApi()

    try:
        # List all transcripts and select English
        transcript_list = ytt_api.list(video_id)
        transcript = transcript_list.find_transcript(['en'])
        transcript_data = transcript.fetch()
    except Exception as e:
        print(f"❌ Could not fetch transcript: {e}")
        return ""

    # Combine text (access .text attribute for each snippet)
    full_text = " ".join([entry.text for entry in transcript_data])
    return full_text



# -----------------------------
# Example usage
# -----------------------------
if __name__ == "__main__":
    youtube_url = input("Enter YouTube URL: ").strip()
    transcript_text = get_transcript_from_url(youtube_url)

    if transcript_text:
        print("\n--- Transcript ---\n")
        print(transcript_text)
    else:
        print("No transcript available.")
