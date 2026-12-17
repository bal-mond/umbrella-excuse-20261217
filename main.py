import os

LINE = "I didn't abandon you — I saw the wind snap my brother inside-out, so I took the first taxi and now I live as a coat rack."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
