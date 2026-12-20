import os, sys
LINE = "I already ate three peas: one, two, and the one still hiding under my tongue, so no more peas, thank you."
def checked(text):
    if not text.strip() or len(text) > 120 or "\n" in text or "\r" in text:
        raise SystemExit("entry must be one non-empty line of at most 120 characters")
    return text
if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(checked(LINE))
