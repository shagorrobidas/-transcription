import whisper
import os
from pathlib import Path


def batch_video_to_text(video_folder):
    """
    Process multiple videos efficiently
    """
    model = whisper.load_model("base")
    video_paths = list(Path(video_folder).glob("*.mp4"))
    
    for video_path in video_paths:
        print(f"Processing: {video_path.name}")
        
        result = model.transcribe(
            str(video_path),
            fp16=True,
            verbose=False
        )
        print(result["text"])

# Usage
batch_video_to_text("/home/shagor/Desktop/text/videoplayback.mp4")