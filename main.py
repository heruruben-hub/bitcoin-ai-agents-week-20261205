import os

ENTRY = (
    "Next week Bitcoin will grind sideways while AI agents quietly automate "
    "more trading, payments, and on-chain decisions than most humans notice."
)


def main():
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
