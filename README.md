# Circular Coprime Cover

An original Div1/Div2-style competitive programming problem. Cover a circular array by disjoint clockwise segments, each of length <= `L` and gcd = 1, minimizing the number of segments (or output `-1` if impossible).

This repo contains:

- Full problem statement
- Editorial-style solution outline
- Correct Python solution
- Strong tests (including tricky edge cases)
- Optional brute-force checker and random generator
- Three **wrong** Qwen attempt

---

## Quick Start

### Run the official solution on one test

```bash
python3 solution.py < test_cases/1.in
cat test_cases/1.out
```

### Run all tests and verify output

```bash
for i in 1 2 3 4 5 6; do
  echo "== Case $i =="
  python3 solution.py < test_cases/$i.in | diff -u - test_cases/$i.out || exit 1
done
echo "All tests passed"
```

---

## Problem Summary

- Input: Multiple test cases. For each test case:

  - `n` (1 <= n <= 2e5), `L` (1 <= L < n)
  - Array `a[1..n]` with `1 <= a_i <= 1e9`
  - Sum of `n` over all tests <= 2e5

- A **segment** is a contiguous clockwise block on the circle (wrapping allowed).
- A segment is **good** if:

  - `gcd(segment) == 1`, and
  - `length(segment) <= L`

- Task: Partition the circle into good segments with **minimum** count, or print `-1` if impossible.

See [problem.md](./problem.md) for the exact Codeforces-style statement.

---

## Files & Structure

```
qwen/
  conversations.md     # links + notes
  run_01.py
  run_02.py
  run_03.py

test_cases/
  1.in / 1.out
  2.in / 2.out
  3.in / 3.out
  4.in / 4.out
  5.in / 5.out
  6.in / 6.out

idea.md                # Design diary
problem.md             # Problem statement (CF style)
solution.md            # Editorial with full approach and complexity
solution.py            # Optimal solution (Python)
solution_bf.py         # brute-force checker
generator.py           # random input generator
requirements.json      # { "time": 2, "space": 256 }
README.md              # This file
```

---

## Approach

- Duplicate array: `b = a + a` to linearize wrap.
- **Right-to-left gcd frontier** at every index:

  - Maintain compressed states `(gcd, earliest_end)` for subarrays starting here, capped by length `L`.
  - Frontier size is `O(log A)`; total build in `O(n log A)`.

- For each index `i`, let `nxt[i]` be the earliest end of a gcd-1 segment of length <= `L`.
- **Binary lifting** over the jump function `J(i) = nxt[i] + 1`:

  - For each starting offset `s`, count minimal jumps to pass `s + n - 1`.
  - Take the minimum over all `s`.

Complexity: `O(n log A + n log n)` time, `O(n log n)` memory.

Details in [solution.md](./solution.md).

---

## Example

**Input**

```
2
4 2
2 3 4 9
3 1
2 3 4
```

**Output**

```
2
-1
```

Explanation:

- `n=4, L=2`: one optimal cover is `[2,3]` and `[4,9]` (both length 2, both gcd 1).
- `n=3, L=1`: any gcd-1 segment needs length 2, exceeding `L`.

---

## Qwen Attempts: Why They Fail

- `run_01.py` - Treats it like a jump-game from any "reachable" offset instead of starting the next segment exactly after the previous one, so it "covers holes" (undercounts) and also risks TLE due to naive per-position gcd scans.
- `run_02.py` - It wrongly assumes gcd hitting 1 is monotone with length (breaking on first non-1), misindexes circular DP (mixing start/end), and is super-quadratic-so it misses valid segments and likely TLEs.
- `run_03.py` - It greedily takes max_jump (the longest <= L) instead of chaining the shortest valid gcd-1 segments, so it can jump into dead ends and miss feasible covers.

See [qwen/conversations.md](./qwen/conversations.md) for links.

---

## Brute-Force

Brute-force checker (for tiny `n <= 14`):

```bash
printf "1\n5 3\n2 3 4 9 10\n" | python3 solution_bf.py
```

## Random Generator

Run:

```bash
python3 generator.py [t=12] [min_n=3] [max_n=50] [maxv=1000000000] [seed=0] > in.txt
```

- `t`: number of cases
- `min_n`, `max_n`: size range for `n`
- `maxv`: max value of `a[i]`
- `seed`: RNG seed (reproducible)

Example:

```bash
# 20 cases, n between 5 and 80, values up to 1e6, RNG seed = 42
python3 generator.py 20 5 80 1000000 42 > in.txt
python3 solution.py < in.txt
```
