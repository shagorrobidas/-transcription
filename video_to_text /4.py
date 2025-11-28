import time
import whisper

def benchmark_models(video_path):
    """Compare different model speeds"""
    models = ["tiny", "base", "small", "medium"]
    
    for model_size in models:
        start_time = time.time()
        
        model = whisper.load_model(model_size)
        result = model.transcribe(video_path, verbose=False)
        print(result["text"])
        
        end_time = time.time()
        duration = end_time - start_time
        
        word_count = len(result["text"].split())
        words_per_second = word_count / duration if duration > 0 else 0
        
        print(f"{model_size:6} | {duration:6.2f}s | {word_count:4} words | {words_per_second:5.1f} w/s")

# Usage
benchmark_models("/home/shagor/Desktop/text/videoplayback.mp4")