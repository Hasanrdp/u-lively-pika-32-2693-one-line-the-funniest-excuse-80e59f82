# One Line: The Funniest Excuse for Calling in Sick

[![make.fun](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/Hasanrdp/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/Hasanrdp/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)

Entry for the [make.fun bounty "One Line: The Funniest Excuse for Calling in Sick"](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82): a single one-line excuse for calling in sick to work, at most 160 characters, judged two at a time.

## What it does

`main.py` is a small deterministic Python program. When run, it writes one
sick-day excuse line (133 characters) to `/output/entry.txt` — nothing else,
no network, no randomness, the same text on every run. Before writing, it
checks the line against a pinned byte count and sha256, then reads the file
back to confirm the bytes landed exactly.

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

## Layout

- `main.py` — the entrypoint; writes the excuse to `/output/entry.txt`
- `LICENSE` — MIT
- `.makefun/owner.json` — the payout wallet for this entry
