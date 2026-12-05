import os

LINE = (
    "Gold: central-bank buying cushions it if real yields stay high, "
    "while a leverage washout can erase Bitcoin's store-of-value case."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140 or "\n" in LINE or not LINE.strip():
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
