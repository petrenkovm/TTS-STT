# plot_wer.py

import pandas as pd
import matplotlib.pyplot as plt
import os

INPUT_CSV = "outputs/output.csv"
OUTPUT_PLOT = "outputs/wer_plot.png"

def plot_wer(csv_path=INPUT_CSV, save_path=OUTPUT_PLOT):
    if not os.path.exists(csv_path):
        print(f"❌ CSV файл не найден: {csv_path}")
        return

    df = pd.read_csv(csv_path)
    if "WER" not in df.columns:
        print("❌ Колонка 'WER' отсутствует в CSV.")
        return

    plt.figure(figsize=(8, 4))
    plt.bar(range(len(df)), df["WER"], tick_label=df["text"], color="skyblue")
    plt.title("📊 Word Error Rate (WER)")
    plt.xlabel("Аудиофайл")
    plt.ylabel("WER")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(save_path)
    print(f"✅ График сохранён: {save_path}")

if __name__ == "__main__":
    plot_wer()
