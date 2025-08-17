# 🛠️ Setup Guide: TTS-STT Pipeline

## 📦 Установка зависимостей

Создай виртуальное окружение и установи зависимости:

```bash
python -m venv .venv
source .venv/Scripts/activate  # Windows
# или
source .venv/bin/activate      # Linux/macOS

pip install -r requirements.txt

📁 Структура проекта:
TTS_STT/
├── audio/                # Сгенерированные .wav файлы
├── outputs/              # CSV и графики
├── tts_module.py         # Модуль TTS
├── stt_module.py         # Модуль STT
├── run_pipeline.py       # Главный скрипт
├── requirements.txt
├── README.md
├── setup_guide.md
├── Makefile
└── .gitignore

## 🚀 Запуск пайплайна
python run_pipeline.py

## 📄 Результаты:
.wav файлы → audio/
Распознанный текст + WER → outputs/output.csv
График WER → outputs/wer_plot.png

## 🧪 Проверка
Убедись, что в output.csv есть колонки file, recognized, WER. Если WER ≈ 0.0 — всё работает отлично ✅