import pandas as pd

df = pd.DataFrame({
    "text": [
        "Hello, this is a test.",
        "Speech synthesis and recognition are working together.",
        "Let's evaluate the transcription quality."
    ]
})
df.to_csv("data/input.csv", index=False)
