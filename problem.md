# Circular Coprime Cover

You are given a circular array of `n` positive integers `a_1,a_2,...,a_n` (indices are taken modulo `n`) and an integer `L(1 <= L < n)`.

A **segment** on the circle is any contiguous block taken clockwise; it may wrap past `n` to `1`.
A segment is **good** if:

- the gcd of all its elements equals `1`, and
- its length (number of elements) is at most `L`.

You may choose any starting position on the circle. Your task is to cover **all** `n` positions by pairwise disjoint good segments taken clockwise (i.e., a partition of the circle into good segments). Among all valid covers, find the **minimum number of segments**. If no valid cover exists, print `-1`.

### Input

The first line contains a single integer `t` - the number of test cases.

Each test case consists of two lines:

- The first line contains two integers `n` and `L (1 <= n <= 2 * 10^5, 1 <= L < n)`.
- The second line contains `n` integers `a_1,a_2,...,a_n` `(1 <= a_i <= 10^9)`

It is guaranteed that the sum of `n` over all test cases does not exceed `2 * 10^5`.

### Output

For each test case, print a single integer - the minimum number of good segments needed to cover the circle, or `-1` if it is impossible.

### Notes

- Segments must be disjoint and their concatenation (in clockwise order) must visit each position exactly once.
- A segment may wrap, but its length must not exceed `L`.
- Taking the entire circle as one segment is not allowed because `L<n`.

### Examples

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

**Explanation**

- In the first test, one optimal cover is `[2,3]` and `[4,9]`; both segments have gcd `1` and length `2 <= L`.
- In the second test, any gcd-`1` segment has length `2`, but `L=1`, so a cover is impossible.
