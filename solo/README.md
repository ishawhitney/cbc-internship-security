# Build it yourself: Count per country

The security team asks you for one function. Nobody gives you the code: you write it, and GitHub checks it for you.

## The task

For every country, count the sign-in attempts whose fails is at least t. Return a list of [country, count] pairs, only for a country that has at least one. Biggest count first; when two counts are equal, the country that comes first from A to Z goes first.

## Your function

Write `count_at_least(rows, t)` in `solo/solve.py`. Each row is a dict with `id`, `cat` (the country) and `num` (the fails). `load_rows()` in `solo/rows.py` reads your own data file `solo/data.csv` (58 sign-in attempts).

## Rules

- An empty list gives `[]`.
- t that is not a whole number, or smaller than 0: raise ValueError.
- Never change the list you get (sort a copy).
- Only the standard library. No AI-written code: you explain your code to your trainer / mentor in a review call.

## A small example (the first 8 rows, t = 16)

| id | country | fails |
|---|---|---|
| 139 | br | 2 |
| 142 | us | 26 |
| 144 | us | 18 |
| 147 | sg | 4 |
| 148 | de | 7 |
| 151 | us | 28 |
| 152 | de | 13 |
| 153 | us | 25 |

Answer: `[["us",4]]`

## The 6 checks

1-3. Your answer for 3 cases made for you (t = 16, 7, 21 on the first half)
4. An empty list gives []
5. A bad t is refused
6. The rows you got are unchanged

Push to main: the Actions tab runs `solo` and shows Check 1 to Check 6. When all 6 are green, press **Check my 6 checks** in your classroom.

Do not change `solo/test_solo.py`, `solo/rows.py`, `solo/data.csv` or `.github/workflows/solo.yml`: the Check button compares them.
