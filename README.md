# Advent of Code

Personal solutions for [Advent of Code](https://adventofcode.com/).

Each day is a pair of Python 3 scripts under `<year>/day<n>/`:

- `a.py` — part 1
- `b.py` — part 2
- `input.txt` — puzzle input
- `sample_input.txt` — example input, when one is saved with the day

Run a script from the repo root and pass the input file. It prints that part's answer.

```bash
python <year>/day<n>/a.py <year>/day<n>/input.txt
```

## 2026

| Day | Title | Part 1 | Part 2 |
| --- | --- | --- | --- |
| 1 | [Dusty Shed](https://adventofcode.com/2026/day/1) | [`a.py`](2026/day1/a.py) | [`b.py`](2026/day1/b.py) |

Day 1 takes a list of container IDs. Part 1 multiplies the three IDs that appear most often. Part 2 multiplies the three that appear least often. Both scripts print the three IDs they selected and then their product. `sample_input.txt` is the example from the puzzle page.
