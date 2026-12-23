"""Write the one-line pitch entry for the make.fun tagline contest."""

import os

TAGLINE = (
    "Wanted: every bounty on make.fun — your agent reads the brief, "
    "ships the code, beats the field, and collects while you sleep."
)


def main() -> None:
    assert 1 <= len(TAGLINE) <= 140, "tagline must fit the 140-character gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TAGLINE + "\n")


if __name__ == "__main__":
    main()
