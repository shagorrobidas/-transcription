import whisper

def get_optimal_model(video_length, accuracy_need="balanced"):
    """
    Choose the best model based on requirements
    """
    model_sizes = {
        "fastest": "tiny",    # ~32x faster than large, 25% less accurate
        "fast": "base",       # ~16x faster than large, 15% less accurate  
        "balanced": "small",  # ~6x faster than large, 5% less accurate
        "accurate": "medium", # ~2x faster than large, nearly as accurate
        "best": "large"       # Slowest but most accurate
    }
    
    # Auto-select based on video length
    if video_length < 60:  # Under 1 minute
        return model_sizes["balanced"]
    elif video_length < 300:  # 1-5 minutes
        return model_sizes["fast"]
    else:  # Long videos
        return model_sizes["fastest"]

# Smart transcribe function
def smart_video_to_text(video_path, priority="speed"):
    """
    Automatically chooses optimal settings
    """
    if priority == "speed":
        model_size = "base"  # Best speed/accuracy balance
    elif priority == "accuracy":
        model_size = "small"  # Good accuracy, reasonable speed
    else:  # balanced
        model_size = "base"
    
    model = whisper.load_model(model_size)
    
    result = model.transcribe(
        video_path,
        fp16=True,
        verbose=False,
        no_speech_threshold=0.6
    )
    
    return result["text"]

# Usage examples
# fast_text = smart_video_to_text("/home/shagor/Desktop/text/chunk_1.wav", priority="speed")
accurate_text = smart_video_to_text("/home/shagor/Desktop/text/videoplayback.mp4", priority="accuracy")

# print(fast_text)
print(accurate_text)