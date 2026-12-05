"""Write one bold, funny prediction about Bitcoin and AI agents."""

import os

LINE = (
    "Next week Bitcoin will fake a breakout, dump 12% on Tuesday, "
    "then moon on Sunday while AI agents panic-sell the bottom, "
    "buy back higher, and invoice their owners for volatility research."
)

assert 1 <= len(LINE) <= 280
assert LINE.count(".") == 1 and LINE.endswith(".")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
