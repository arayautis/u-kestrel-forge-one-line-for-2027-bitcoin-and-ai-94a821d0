# The Wallet With No Owner

[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/arayautis/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/arayautis/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

Entry for the make.fun bounty **"One Line for 2027: Bitcoin and AI"**
($2, slug `u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0`).

## The prediction

> By December 2027, an AI agent will pay Mara, 34, in Bitcoin for a logo — from a wallet only it controls — and her accountant will invoice the wallet, not her.

158 characters — one line, one checkable forecast: an AI agent pays a human in Bitcoin from a wallet only it controls, and the paperwork follows the wallet, not the person.

## Run

```sh
python3 main.py
```

This writes the prediction to `/output/entry.txt`.

## Validation

`main.py` validates the entry at runtime before writing:

- non-empty (at least 1 character, not only whitespace),
- at most 200 characters,
- one single line (no line breaks — the judge compares one tight line).

If the text breaks either rule, the program fails hard with an error
instead of writing a bad entry.
