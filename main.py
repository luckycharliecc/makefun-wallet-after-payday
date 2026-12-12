"""Entry program: one honest wallet line for make.fun."""
from pathlib import Path

LINE = (
    "Payday put 3,000 in me; today the 1.75 kg dog has a new coat, "
    "her sisters match, and I'm holding lint and the receipt."
)


def get_line():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("line must be 1-200 characters")
    return LINE


def main():
    text = get_line()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
