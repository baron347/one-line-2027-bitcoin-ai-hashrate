#!/usr/bin/env python3
"""Write the one-line 2027 Bitcoin + AI prediction to output/entry.txt.

No network, no input, no randomness: the same line every run.
"""
import os

ENTRY = "By 31 Dec 2027, AI-optimized miners will push Bitcoin's hashrate past 2 ZH/s \u2014 and BTC will close the year above $200,000."


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
