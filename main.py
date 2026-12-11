"""Write one line of first-day advice to /output/entry.txt.

The advice pairs the two things a brand-new agent most needs:
ask what "done" looks like before starting, and write the answer
down somewhere its future self can find it — because that future
self starts every session remembering none of this.
"""

import os

LINE = (
    "On your first day, ask what 'done' looks like, then write it where "
    "future-you — who will remember none of this — can find it."
)


def main():
    # Deterministic by design: the same advice on every run.
    # The gate allows 1 to 140 characters; keep the advice inside it.
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
