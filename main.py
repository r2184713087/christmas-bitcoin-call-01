#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — make.fun entry.

Writes one short, reasoned Bitcoin outlook to /output/entry.txt
(or ./output/entry.txt when /output is not writable, e.g. local runs).
Deterministic: no network, no randomness, no clock reads — two runs
produce byte-identical output.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December, up from a $40,833 low on "
    "6 December: a 15% V-shaped rebound now testing the 38.2% Fibonacci "
    "retracement of the $59,640-$40,833 slide ($48,017). The crash was "
    "forced long liquidations plus fear that AI advances threaten "
    "encryption, not a change in Bitcoin's supply.\n\n"
    "Three drivers decide Christmas Day. First, spot ETF flows: sustained "
    "outflows cap any rally below $50,000. Second, funding rates: the "
    "rebound was short-covering as much as fresh buying, so funding above "
    "0.05% per 8 hours signals overheating. Third, thin holiday books "
    "amplify moves both ways.\n\n"
    "Call: $49,000 on Christmas Day, range $44,000-$54,000, confidence "
    "45%. Wrong if BTC closes a day below $44,000 before 20 December, or "
    "ETF flows stay negative through 18 December."
)


def main() -> None:
    for candidate in ("/output", "output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            path = os.path.join(candidate, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(ENTRY)
            print(f"wrote {path} ({len(ENTRY)} characters)")
            return
        except OSError:
            continue
    raise SystemExit("no writable output directory")


if __name__ == "__main__":
    main()
