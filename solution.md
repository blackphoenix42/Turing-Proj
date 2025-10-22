# Solution Outline

Let `b = a + a` (concatenate to handle wrap). Index `b` from 0 to `2n-1`.

## Step 1: Right-to-left gcd frontier (compressed states) with length cap

Process `i` from `2n-1` down to `0`. Maintain a list `V_{i+1}` of pairs `(g, end)` representing **distinct gcds** of subarrays starting at `i+1` with the _minimal_ end index achieving that gcd.  
Build `V_i` as:

- Start `cur = [(b[i], i)]`.
- For each `(g, e)` in `V_{i+1}` while `(e - i + 1) ≤ L`:
  - `h = gcd(g, b[i])`.
  - If `cur[-1].g == h`, set `cur[-1].end = min(cur[-1].end, e)`; else append `(h, e)`.
    The list stays small: the number of distinct gcds along extensions shrinks at most `O(log A)` times.

Then define

```
nxt[i] = min end among pairs in V_i with gcd == 1 and (end - i + 1) ≤ L, or +∞ if none.
```

## Step 2: Jump table (binary lifting)

Define one jump as `J(i) = nxt[i] + 1`. If `nxt[i] = +∞`, the start is invalid.  
Precompute `up[k][i] = J^{(2^k)}(i)` and treat invalid as `+∞`. This table allows us to skip `2^k` segments at once.

## Step 3: Query each start `s in [0, n-1]`

We must cover the interval `[s, s + n - 1]`. Using the jump table, greedily lift from highest `k` down to `0` while `up[k][pos] <= s + n - 1`; each such lift adds `2^k` segments and sets `pos = up[k][pos]`.  
Finally add `1` for the last jump. Track the minimum over all `s`. If for a start `s` some visited `pos` is invalid, skip this `s`.

## Correctness

- `V_i` is the set of all gcds of subarrays starting at `i` with minimal ends, truncated by length `L`. Any good segment starting at `i` must end at or after `nxt[i]`, so choosing the **shortest** such segment is safe for minimization of the number of segments in a cover.
- The cover after a fixed start is uniquely determined by repeatedly taking shortest good segments; any longer first segment could only increase the count.
- Binary lifting finds the minimal number of jumps to pass `s+n-1`.

## Complexity

The frontier compression yields `O(2n · log A)` state merges. Building `up` costs `O(2n log 2n)`.  
Per start query is `O(log n)`. Overall `O(n log n + n log A)` time and `O(n log n)` memory.
