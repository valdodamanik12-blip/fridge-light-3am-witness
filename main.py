"""Your Fridge Light Saw Everything at 3 A.M.

Writes one line (160 characters or fewer), spoken by the fridge light,
to entry.txt in the output directory.
"""

import os

LINE = (
    "3 a.m. in my light, fork in your sister's birthday cake, "
    "whispering 'I'm saving her from herself.' "
    "Blame the dog at breakfast; he still can't reach my handle."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError(f"line must be 1-160 characters, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
