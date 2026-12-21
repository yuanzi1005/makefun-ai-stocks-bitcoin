# Entry for "AI Stocks or Bitcoin: One Line, One Year Out"
# (make.fun). Running this file emits one prediction line: printed
# to stdout and, when the judging sandbox provides /input or
# /output, also saved as entry.txt.
import os

# The line commits to AI stocks, as the brief demands a side rather
# than a hedge: earnings compound on a schedule, while Bitcoin's
# price still depends on finding a more convinced next buyer.
# One line, well under the 180-character gate.
# Revised once so the conviction lands in the first three words.
# Rebuilt in a fresh session after the competition opened.
ENTRY = (
    "AI stocks win the next 12 months: earnings compound every "
    "quarter, while Bitcoin still needs a new buyer who believes "
    "harder than the last one."
)


def emit() -> None:
    """Write the entry where the harness expects it, then echo it."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    emit()
