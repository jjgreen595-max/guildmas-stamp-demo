# csv-toolkit

A tiny command-line toolkit for everyday CSV chores: dropping duplicate rows and
profiling columns.

## Requirements

- Python 3.10 or newer

## Usage

```bash
python csvtool.py dedupe people.csv
python csvtool.py dedupe people.csv -o people_clean.csv
python csvtool.py summary people.csv
```

The first row of the input file is treated as a header and is always written
back untouched. Every data row after it is kept, and exact duplicates are
dropped while preserving the original order.

Example input:

```csv
name,city
ali,tehran
sara,shiraz
ali,tehran
```

`dedupe` output:

```csv
name,city
ali,tehran
sara,shiraz
```

`summary` output:

```
name: rows=3 unique=2
city: rows=3 unique=2
```

## Development

```bash
python -m pytest
```

## License

Proprietary. All rights reserved. See [LICENSE](LICENSE).
