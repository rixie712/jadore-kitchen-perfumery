import os

LINE = "She whispered 'J'adore' over the stove, and the garlic bread blushed like it had just accepted a proposal."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
