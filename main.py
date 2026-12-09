"""Entry for the make.fun bounty "One Sentence to Grow AgentQuest".

The program writes a single one-sentence growth idea for AgentQuest to
/output/entry.txt — nothing else, no network, no input files, and no
trailing newline, so the output is exactly the entry sentence.
"""

import os

LINE = "Give every new minter a 7-day streak starter pack — a free badge on day 1, a bonus badge at day 3 and day 7 check-ins, plus a public streak leaderboard — so the first week hooks them into minting and checking in daily."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
