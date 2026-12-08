"""Assemble a houseplant's one-line performance review of its caretaker.

The line is built from small plant-voiced fragments so each complaint
(watering, rotation, dust, light) lands in order before the verdict.
"""

import os


def opening():
    return "Performance note:"


def complaints():
    return [
        "he waters me on a hunch",
        "rotates me twice a year",
        "dusts my leaves never",
    ]


def survival():
    return "I photosynthesize on thirst and window-leaning optimism"


def verdict():
    return "Rating: rooted, cannot quit."


def build_line():
    middle = ", ".join(complaints())
    return f"{opening()} {middle} — {survival()}. {verdict()}"


def write_line(line):
    # Prefer the grader's /output, fall back to ./output when it refuses.
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            target = os.path.join(out_dir, "entry.txt")
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(line)
            return target
        except OSError:
            continue
    raise OSError("no writable output directory found")


def main():
    write_line(build_line())


if __name__ == "__main__":
    main()
