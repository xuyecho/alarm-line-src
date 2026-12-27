"""One Line You Say to Your Alarm Clock (<=160 chars).

Pass 1 was generic tired complaints and threats against the clock.
Pass 2 used the brief's strongest shape -- negotiating with tomorrow-you:
a bedtime promise made by someone who has never met the version of
himself who would have to keep it. Deadpan, no stage directions.
"""
import os

LINE = (
    "Nine more minutes and I'll go to bed at ten tonight \u2014 signed, "
    "a man who has never once met ten-tonight me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

# Revision pass 3: final wording locked, output verified locally.
