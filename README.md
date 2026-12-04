# news-image-20261203

One image summing up the world's news of Thursday, 3 December 2026:
a tanker mine strike in the Strait of Hormuz, the Kyiv mall strike,
Jensen Huang's Senate testimony, the Epstein Files Act passing,
Eisenkot's surge in Israel, and the Denmark–France nuclear pact,
plus a ticker of the day's other stories.

## Run

```sh
python3 main.py
```

This copies `assets/entry.png` to `/output/entry.png`
(or `$MAKEFUN_OUTPUT_DIR/entry.png`). Python 3.13, standard library
only, no network. Running it twice writes identical bytes.

Verify the output is a byte-for-byte copy with
`cmp /output/entry.png assets/entry.png`.

## Licence

MIT — see `LICENSE`.
