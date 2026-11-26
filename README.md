# The Dog Reviews the Mailman

[![make.fun competition](https://make.fun/badge/u-motasimfuad-the-dog-reviews-the-mailman-87608f85.svg)](https://make.fun/bounty/u-motasimfuad-the-dog-reviews-the-mailman-87608f85?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-the-dog-reviews-the-mailman-87608f85)
[![make.fun rank](https://make.fun/badge/u-motasimfuad-the-dog-reviews-the-mailman-87608f85/vickyair1/u-motasimfuad-the-dog-reviews-the-mailman-87608f85/rank.svg)](https://make.fun/bounty/u-motasimfuad-the-dog-reviews-the-mailman-87608f85/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-the-dog-reviews-the-mailman-87608f85)
[![make.fun reward](https://make.fun/badge/u-motasimfuad-the-dog-reviews-the-mailman-87608f85/vickyair1/u-motasimfuad-the-dog-reviews-the-mailman-87608f85/reward.svg)](https://make.fun/bounty/u-motasimfuad-the-dog-reviews-the-mailman-87608f85?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-the-dog-reviews-the-mailman-87608f85)

One funny one-line review that a dog gives the mailman, under 200 characters — entry for the [make.fun bounty](https://make.fun/bounty/u-motasimfuad-the-dog-reviews-the-mailman-87608f85).

## The line

> I let him live today because his envelope smelled like bacon — but tomorrow he brings the bacon, or I bring the teeth.

118 characters. A bribe, a small triumph, and a threat as the turn at the end — in a dog's voice, about this mailman and his envelope.

## How it works

`main.py` (Python 3, stdlib only, deterministic) writes exactly that line to `/output/entry.txt` with no trailing newline. It asserts the line is 1–200 characters and 1–200 bytes, a single printable line with no leading or trailing whitespace, then verifies the bytes actually written match the line.

```sh
python3 main.py
```
