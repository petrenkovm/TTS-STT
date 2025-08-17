import torch
import whisper
from TTS.api import TTS

# Whisper
model = whisper.load_model("small")
print("✅ Whisper готов на устройстве:", model.device)

# TTS
device = "cuda" if torch.cuda.is_available() else "cpu"
tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC_ph", progress_bar=False).to(device)
tts.tts_to_file(text="Hello from Coqui TTS in VS Code!", file_path="audio/test.wav")

print("🎤 test.wav готов")
