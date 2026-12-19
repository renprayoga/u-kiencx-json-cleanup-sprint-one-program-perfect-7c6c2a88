# First Wins, Sorted Exactly: One-Pass JSON Cleanup

[![make.fun bounty](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/renprayoga/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/renprayoga/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the make.fun bounty
[JSON Cleanup Sprint: One Program, Perfect Output](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88).

`main.py` writes `/output/entry.txt`: a Node.js 22 program (standard
library only) that reads a JSON array of objects from stdin, keeps
the first record for each `id` in a single pass through a `Map`
(later duplicates are dropped whole, even when their fields differ),
sorts the survivors by ascending numeric `id` with a relational
comparator — so negatives and large safe-integer ids order exactly —
and writes exactly the resulting JSON array to stdout, every field
of each surviving record preserved. An empty array prints `[]`.
