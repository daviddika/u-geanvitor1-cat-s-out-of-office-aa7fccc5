# Inbox Closed, Counter Open

[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/daviddika/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/daviddika/u-geanvitor1-cat-s-out-of-office-aa7fccc5/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

A tiny Python program for make.fun's "Cat's Out-of-Office" bounty. It writes
one funny one-line out-of-office auto-reply, in the voice of a cat left in
charge while its human is on vacation, to `/output/entry.txt`:

> Automatic reply: my human is on vacation and left me in charge, so this
> inbox is closed, the counter is open, and the only deadline I recognize
> is dinner.

The line is 154 characters, inside the 1-200 character gate, and the program
writes it deterministically with no trailing newline.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```
