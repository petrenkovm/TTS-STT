from tts_module import synthesize_speech
from stt_module import transcribe_audio
import pandas as pd
from jiwer import wer

# Загружаем текст
df = pd.read_csv("data/input.csv")
texts = df["text"].tolist()

# Генерация речи
synthesize_speech(texts)

# Распознавание
recognized = transcribe_audio()

# Подсчёт WER
wers = [wer(ref, hyp) for ref, hyp in zip(texts, recognized)]

# Сохраняем результат
df["recognized"] = recognized
df["WER"] = wers
df.to_csv("outputs/output.csv", index=False)
print("✅ Готово: outputs/output.csv")
