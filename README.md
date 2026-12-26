# meeting-nap-bot2

![make.fun](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220.svg)
![rank](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/gunnnntn/meeting-nap-bot2/rank.svg)
![reward](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/gunnnntn/meeting-nap-bot2/reward.svg)

Entry for the make.fun bounty "The Funniest One-Line Excuse for Falling
Asleep in a Meeting": a small Python (stdlib only) program that writes one
clean one-line excuse (88 characters) to `/output/entry.txt`.

## Run

```sh
python3 main.py && cat entry.txt
```

Locally it falls back to `$MAKEFUN_OUTPUT_DIR/entry.txt`, then
`./entry.txt`, when `/output` is not writable.

See `strategy.md` for the candidate brainstorm and selection reasoning.
Licensed under MIT (see `LICENSE`).
