import os

LINE = "I've been on 1% for three hours. I'm not dying - I'm just staying alive to watch you panic in 4K."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
