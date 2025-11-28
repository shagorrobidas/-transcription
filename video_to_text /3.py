import whisper
import torch
import gc

class EfficientVideoTranscriber:
    def __init__(self, model_size="base"):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = whisper.load_model(model_size, device=self.device)
        
    def transcribe_video(self, video_path, language=None):
        """Optimized transcription with memory management"""
        
        # Clear GPU cache if using CUDA
        if self.device == "cuda":
            torch.cuda.empty_cache()
        
        result = self.model.transcribe(
            video_path,
            language=language,
            fp16=(self.device == "cuda"),
            verbose=False,
            temperature=0.0,  # Deterministic output for consistency
            best_of=1,  # Faster decoding
            beam_size=1  # Faster decoding
        )
        
        return result["text"]
    
    def cleanup(self):
        """Free memory"""
        del self.model
        gc.collect()
        if self.device == "cuda":
            torch.cuda.empty_cache()

# Usage
transcriber = EfficientVideoTranscriber("base")
text = transcriber.transcribe_video("/home/shagor/Desktop/text/videoplayback.mp4")
transcriber.cleanup()
print(text)
