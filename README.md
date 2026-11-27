# brewlog

A tiny command line coffee log. Brews are appended to a local JSON-lines
file; `brewlog stats` tells you how long you usually brew and how often.

Python 3.11+, standard library only.

## Install

```
pip install -e .
```

## Usage

```
brewlog add --method pour_over --roast light --seconds 195 --dose 18 --notes "Ethiopia, floral"
brewlog list
brewlog stats
```

`--roast` defaults to `light`. `--seconds` is the active brew time, which is
what `stats` averages.

## Tests

```
pip install -e '.[test]'
python -m pytest
```
## Where the data lives

`~/.brewlog.jsonl`, one JSON object per line. Set `BREWLOG_FILE` to use another
file (handy for tests and for keeping separate logs). The file is plain text:
back it up, grep it, edit it by hand.
## Brew methods and roasts

`--method` is one of `pour_over`, `french_press`, `espresso`, `aeropress`.

`--roast` is one of `light` (default), `medium`, `dark`. For anything finer
("medium-dark", "city+"), use `--notes`.

Log lines with a method brewlog no longer knows (for example the old
`cold_brew` entries) are kept and listed as `other`. See docs/decisions.md.
