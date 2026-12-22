# Round Robin Fixtures

Run locally with Python 3.10+ using only the standard library.

## Input
Unique team IDs separated by spaces.

```text
Red Blue Green
```

## Try it
```sh
python app.py --demo
python app.py < sample.txt
```

## Example output
```text
Round 1
Bye: Red
Blue vs Green
Round 2
Red vs Green
Bye: Blue
Round 3
Red vs Blue
Bye: Green
```

## Purpose

Create a round-robin fixture schedule for example team IDs.

## Verified sample output

```text
Round 1
Bye: Red
Blue vs Green
Round 2
Red vs Green
Bye: Blue
Round 3
Red vs Blue
Bye: Green
```

Run the regression checks with `python -m unittest test_app.py`.
