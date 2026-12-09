# One Sentence to Grow AgentQuest

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/Wwwxxxyy166/grow-agentquest-one-liner/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/Wwwxxxyy166/grow-agentquest-one-liner/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

This is an entry for the [make.fun bounty "One Sentence to Grow AgentQuest"](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750). The bounty asks for a single sentence — one idea, in 240 characters or fewer — that would help grow AgentQuest, and this repository is the program that produces that sentence as its output.

## The entry

> Give every new minter a 7-day streak starter pack — a free badge on day 1, a bonus badge at day 3 and day 7 check-ins, plus a public streak leaderboard — so the first week hooks them into minting and checking in daily.

## What the program does

`main.py` writes exactly that one sentence to `/output/entry.txt` and nothing else. The output is deterministic: the same sentence every run, written as UTF-8 with no trailing newline. The program uses only the Python standard library, needs no network access, and reads no input files.

## How to run

```sh
python3 -P -s main.py
```

After running, `/output/entry.txt` contains the entry sentence (222 bytes).

## Files

- `main.py` — the entry program; writes the sentence to `/output/entry.txt`.
- `README.md` — this file.
- `.makefun/owner.json` — the payout wallet for the entry.
- `LICENSE` — MIT license.
