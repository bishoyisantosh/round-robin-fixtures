"""Unique team IDs separated by spaces.

Run python app.py --demo or python app.py < input.txt
Example input:
Red Blue Green
"""
import sys


EXAMPLE = "Red Blue Green"


def require(condition):
    if not condition:
        raise ValueError("Check input range or format")


def report(raw):
    require(raw.strip())
    words = raw.split()
    teams = words[:]
    require(2 <= len(teams) <= 128 and len(set(teams)) == len(teams))
    if len(teams)%2:
        teams.append(None)
    half = len(teams)//2
    for turn in range(1,len(teams)):
        print("Round", turn)
        for a,b in zip(teams[:half], reversed(teams[half:])):
            if None in (a,b):
                print("Bye:", a or b)
            else:
                print(a, "vs", b)
        teams.insert(1, teams.pop())


if __name__ == "__main__":
    if sys.argv[1:] == ["--help"]:
        print(__doc__)
    else:
        try:
            report(EXAMPLE if sys.argv[1:] == ["--demo"] else sys.stdin.read())
        except (ValueError, ArithmeticError, IndexError, RecursionError):
            sys.exit("Invalid input. Run python app.py --help for an example.")
