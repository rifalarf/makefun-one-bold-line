"""Deterministic one-line entry for make.fun: Crypto and AI Predictions for 2027."""

from pathlib import Path

PREDICTION = (
    "By the end of 2027, AI agents will sign more on-chain transactions than humans."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_LENGTH = 200


def write_entry(path: Path = OUTPUT_PATH, prediction: str = PREDICTION) -> Path:
    """Write the single-line prediction to the output path deterministically."""
    line = prediction.strip()
    if any(ord(c) < 32 for c in line) or not (1 <= len(line) <= MAX_LENGTH):
        raise ValueError(
            f"Entry must be 1 to {MAX_LENGTH} characters with no control characters."
        )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{line}\n", encoding="utf-8", newline="\n")
    return path


def main() -> None:
    write_entry(OUTPUT_PATH)


if __name__ == "__main__":
    main()
