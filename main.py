"""Bitcoin Next Friday: One Number, One Reason.

Writes a single exact Bitcoin USD price call for next Friday, with the
single sharpest market reason behind it, to /output/entry.txt.
Pure stdlib Python 3.13: no dependencies, no network.
"""

import os

LINE = (
    "$49,850 next Friday: the Dec 10 flush washed out leveraged longs, "
    "and spot bids now absorb miner selling while crowded shorts cover "
    "into thin liquidity."
)


def main() -> None:
    # Gate: UTF-8 text of 1-160 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
