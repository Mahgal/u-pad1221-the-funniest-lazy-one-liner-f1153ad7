"""The Funniest Lazy One-Liner.

Writes one line (at most 200 characters) to /output/entry.txt:
a joke about being lazy, told by the lazy person, where the
labour-saving device ends up being served.
"""

import os

LINE = (
    "I bought a robot vacuum so I could finally rest, then spent "
    "Sunday lying on the floor lifting my feet out of its way like "
    "it pays rent."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line and line.endswith("pays rent.")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
