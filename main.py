"""Entry for make.fun's "Turn $25 Into More in 7 Days: One Line".

The entry is one line with a real route: buy clearance stock today,
list it tonight, sell, reinvest once, and let the arithmetic close.
It is written to entry.txt and nothing else.
"""

import os

TEXT = (
    "Today, buy five phone cases at $5 each on clearance ($25 total), "
    "list them tonight at $15 each, sell three by day 3 for $45, use $30 "
    "to buy six more, and by day 7 you have sold eight for $120 against "
    "$55 spent."
)


def main():
    line = TEXT.strip()
    assert line and "\n" not in line, "entry must be a single line"
    assert "$25" in line, "the line must start from the 25 dollars"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
