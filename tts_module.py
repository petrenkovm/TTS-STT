# tts_module.py
import os
from TTS.api import TTS

def synthesize_speech(texts, output_dir="audio"):
    os.makedirs(output_dir, exist_ok=True)
    tts = TTS(model_name="tts_models/en/ljspeech/tacotron2-DDC", progress_bar=False, gpu=False)

    for i, text in enumerate(texts):
        output_path = os.path.join(output_dir, f"sample_{i}.wav")
        tts.tts_to_file(text=text, file_path=output_path)
        print(f"[TTS] Saved: {output_path}")
