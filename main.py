import os

ENTRY = "Blister cherry tomatoes in a dry pan until they slump and sweeten, toss with spaghetti and torn burrata; starchy pasta water turns their juice into silk."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
