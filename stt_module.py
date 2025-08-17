# stt_module.py
import os
import pandas as pd
import whisper

def transcribe_audio(input_dir="audio", output_csv="outputs/output.csv"):
    model = whisper.load_model("base")
    results = []

    for file in sorted(os.listdir(input_dir)):
        if file.endswith(".wav"):
            path = os.path.join(input_dir, file)
            print(f"[STT] Transcribing: {path}")
            result = model.transcribe(path)
            results.append({
                "file": file,
                "recognized": result["text"]
            })

    df = pd.DataFrame(results)
    df.to_csv(output_csv, index=False)
    print(f"[STT] Saved results to: {output_csv}")

    # ✅ Возвращаем список распознанных текстов
    return [row["recognized"] for row in results]
