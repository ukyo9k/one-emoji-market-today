#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun bounty entry.

Sunday 6 December 2026: Bitcoin crashed to ~$40,833 on Saturday, its lowest
since January 2024, down ~26% in a week and ~65% from its $126,080 all-time
high. The trigger was not a rate decision or an ETF flow — it was physics:
the US NSA's 2 December advisory telling national-security operators to hurry
their move to post-quantum cryptography, after AI companies disclosed
quantum-computing advances. Traders suddenly priced in the idea that the
cryptography underpinning the whole market might have an expiry date.
A record $3.76B of leveraged positions was liquidated on 4 December, another
$1.92B on the 5th; Ether even lost the #2 market-cap spot to Tether's USDT.
Meanwhile the one token that surged — Starknet, +44% — did so precisely
because it markets itself as quantum-resistant.

So the market today is not a rocket, not a chart, not a scream. It is an
atom: the week quantum computing walked into the room and the entire crypto
market remembered it runs on math that might one day be breakable.

The pick: U+26A2 ATOM SYMBOL — one emoji, no words, no trailing newline.
"""

import os
import tempfile

EMOJI = "\u26a2"  # ATOM SYMBOL — the quantum scare that crashed the market

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Atomic write: a crashed or interrupted run can never leave a partial
    # entry behind — the file appears only once, complete, via os.replace.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    payload = EMOJI.encode("utf-8")
    assert len(EMOJI) == 1 and payload, "entry must be exactly one emoji"
    fd, tmp_path = tempfile.mkstemp(
        dir=os.path.dirname(OUTPUT_PATH), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(payload)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    # Self-check: read back exactly what the grader will read and confirm
    # it is one UTF-8 character and nothing else.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == payload, "entry.txt does not hold exactly the emoji"


if __name__ == "__main__":
    main()
