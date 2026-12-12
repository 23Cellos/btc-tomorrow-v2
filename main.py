"""Write the one-line entry to /output/entry.txt."""

import os

LINE = 'BTC closes down at $46,450 tomorrow as thin Sunday liquidity amplifies pre-Monday US spot ETF outflow hedging below $48k.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
