# Tiny LIS

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/wantakimax6/tiny-lis/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/wantakimax6/tiny-lis/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

Entry for the [make.fun bounty "Tiny LIS: Shortest Python Subsequence Solver Wins"](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817): the shortest valid Python program that prints the length of the longest strictly increasing subsequence for every test case.

## How it works

`main.py` (Python 3.13, standard library only) reads the single case file from `/input`, parses every integer lazily with `map(int, ...)`, and keeps the classic `tails` array: for each value, `bisect_left` finds where it belongs, and a slice assignment either replaces that tail or appends a new one. Equal values replace, never extend, so the subsequence stays strictly increasing. Each case costs O(N log N), and the answer is the length of `tails`.

The program finds its input file with `os.listdir('/input')` and writes the answers to the matching `/output/<id>.out`, one length per line. It was checked against the kit's three public examples (including the 50,000-number case) and against a naive O(N^2) LIS on random small inputs.

## Verification

Kit examples ex1-brief, p01-edges, p02-big all pass (p02-big: 0.08s, cap 4s). 82 edge cases (N=1, all equal, decreasing, increasing, negatives, INT32 extremes) match a naive O(N²) LIS exactly. Worst case T=50×N=50000: 2.02s.
