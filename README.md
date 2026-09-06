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

`--roast` defaults to `medium`. `--seconds` is the active brew time, which is
what `stats` averages.

## Tests

```
pip install -e '.[test]'
python -m pytest
```
