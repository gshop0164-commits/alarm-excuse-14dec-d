import os

LINE = "You hit snooze nine times — at that point I'm not your alarm clock, I'm just a very punctual enabler."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
