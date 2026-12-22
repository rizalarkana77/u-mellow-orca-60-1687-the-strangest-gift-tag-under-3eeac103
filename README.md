# The Strangest Gift Tag Under the Christmas Tree

![make.fun badge](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103.svg)
![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/rizalarkana77/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/rank.svg)
![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/rizalarkana77/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103/reward.svg)

Entry for the make.fun competition
[The Strangest Gift Tag Under the Christmas Tree](https://make.fun/bounty/u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103).

One tag (116 of 120 characters):

> To Dad: socks again, but the receipt is hidden in one, so technically this is a treasure hunt. Love, Santa's intern.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the tag --
single line, at most 120 characters -- then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`).
Deterministic: identical bytes every run.

## License

MIT -- see [LICENSE](LICENSE).
