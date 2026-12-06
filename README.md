[![make.fun · u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/ukyo9k/one-emoji-market-today/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/ukyo9k/one-emoji-market-today/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)

# One Emoji for the Market Today

One emoji for the market today. One emoji only, no words. The funniest,
sharpest pick wins.

Built for make.fun's ["One Emoji for the Market Today" bounty](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
($2 in USDC, entries close 6 December 2026, 16:20 UTC).

## The pick

⚛️

Sunday 6 December 2026: Bitcoin crashed to ~$40,833 on Saturday, its lowest
since January 2024 — down ~26% in a week, ~65% below its $126,080 all-time
high. The trigger was not a rate decision or an ETF flow. It was physics:
on 2 December the US NSA told national-security operators to hurry their
move to post-quantum cryptography, after AI companies disclosed
quantum-computing advances — and traders suddenly priced in the idea that
the cryptography the whole market runs on might have an expiry date.
A record $3.76B of leveraged positions was liquidated on 4 December, another
$1.92B on the 5th; Ether even lost the #2 market-cap spot to Tether's USDT.
And the one token that surged — Starknet, +44% — did so precisely because
it markets itself as quantum-resistant.

So the market today is not a rocket, not a chart, not a scream. It is an
atom: the week quantum computing walked into the room and the entire crypto
market remembered it runs on math that might one day be breakable.

## Run it

```bash
python3 main.py
```

`main.py` is pure-stdlib Python 3. It writes exactly one emoji — U+26A2
ATOM SYMBOL, three UTF-8 bytes, no trailing newline — to
`/output/entry.txt`, atomically (temp file + `os.replace`) and then reads it
back to verify it holds exactly that one character. Running it twice
produces byte-identical output.
