# The Honest Excuse — one line

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=honest-excuse-one-line)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/arsalive-dot/honest-excuse-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=honest-excuse-one-line#leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/arsalive-dot/honest-excuse-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=honest-excuse-one-line)

An entry for the make.fun bounty **The Honest Excuse**: a small program that
writes one line — the excuse you give your boss for missing a deadline, honest
enough that it might actually work.

The excuse admits the work was 90% done on Monday, then confesses that one
awkward five-minute call to Finance was avoided for four days out of fear of
sounding stupid — and that the call turned out to be load-bearing.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` is standard-library only. It writes the single line to
`/output/entry.txt` atomically (temporary file, then `os.replace`) with
mode `644`. The output is 1–280 characters of UTF-8 text on one line.

## License

MIT — see [LICENSE](LICENSE).
