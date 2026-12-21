"""One-line prediction for the make.fun AI stocks bounty.

The prompt forces a choice with a one-year horizon, so hedging
would read as a non-answer. I picked AI stocks: their case
rests on earnings that arrive quarter after quarter, whereas
Bitcoin's case still rests on the next buyer arriving with
more conviction than the last. That contrast fits comfortably
inside the 180-character gate and lands the verdict in the
opening words. Running the file prints the line and also
saves it to /output/entry.txt when the sandbox provides it.
Second pass: verdict still lands in the first three words.
"""
import os

ENTRY = (
    "AI stocks win the next 12 months: earnings compound every "
    "quarter, while Bitcoin still needs a new buyer who believes "
    "harder than the last one."
)


def main() -> None:
    """Emit the prediction to the harness file and to stdout."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
