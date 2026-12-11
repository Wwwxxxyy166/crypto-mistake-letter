import os

ENTRY = "Hey. I know that hollow stomach feeling, staring at the red number like it might apologize. It will not, and that is not a verdict on you. Everyone I know in crypto has a first scar: a fat-fingered send, a coin bought at the exact top, a seed phrase treated like a grocery list. Mine cost me a month of rent and taught me the only lesson that matters: size every bet so that being wrong is boring, not life-changing, and write the reason down before you click, because future you deserves evidence, not vibes. You are still here and still curious, and that counts for more than one bad trade. Take a walk, drink some water, and when you come back we will make the next decision slowly, together."
MAX_CHARS = 700


def validate(text):
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters: {len(text)}")
    return text


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
