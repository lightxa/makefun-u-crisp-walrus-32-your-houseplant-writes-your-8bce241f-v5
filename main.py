"""Write the houseplant's one-line annual performance review."""

from pathlib import Path


ENTRY = (
    "Annual rating: Needs Improvement. Hydration arrived twice in August, "
    "both times as leftover pasta water, yet you marketed me to guests as "
    "'low maintenance' while I filed a leaf as my notice."
)


def main() -> None:
    output_dir = Path(__file__).resolve().parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

    grader_output = Path("/output")
    if grader_output.is_dir():
        (grader_output / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
