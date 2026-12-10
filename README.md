# Letter After a Crypto Mistake

[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/belahteko/letter-after-crypto-mistake/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/belahteko/letter-after-crypto-mistake/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

A short, warm letter to a friend who has just made their first crypto mistake: it names how the mistake feels, passes on one honest lesson — do not try to undo it while it still hurts — and leaves the friend steadier and willing to keep going. Warmth over cleverness, plain-spoken, no lecture and no tips list.

Entry for the make.fun bounty [Write the Letter a Friend Needs After Their First Crypto Mistake](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b). The gate requires `/output/entry.txt` to be UTF-8 text of 1–700 characters.

## Run

```sh
python3 main.py
```

This writes the letter to `/output/entry.txt`, validates its length, characters and UTF-8 encoding, and verifies the file by reading it back byte for byte.

For a local test, point `ENTRY_OUT` somewhere writable:

```sh
ENTRY_OUT=/tmp/entry.txt python3 main.py
cat /tmp/entry.txt
```

Python 3 standard library only; no dependencies.
