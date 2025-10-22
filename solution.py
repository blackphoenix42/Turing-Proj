# Optimal solution for "Circular Coprime Cover"
import sys, math

def build_next_with_limit(b, L):
    m = len(b)
    nxt = [10**18]*m
    frontier = []  # list of (g, end)
    for i in range(m-1, -1, -1):
        new_frontier = [(b[i], i)]
        lastg = b[i]
        for g, e in frontier:
            if e - i + 1 > L:  # cannot extend beyond L, truncate
                break
            h = math.gcd(g, b[i])
            if h == lastg:
                if e < new_frontier[-1][1]:
                    new_frontier[-1] = (lastg, e)
            else:
                new_frontier.append((h, e))
                lastg = h
        frontier = new_frontier
        # find minimal end where gcd==1 and length <= L
        best = None
        for g, e in frontier:
            if g == 1 and (e - i + 1) <= L:
                best = e if best is None else min(best, e)
        if best is not None:
            nxt[i] = best
    return nxt

def solve_case(a, L):
    n = len(a)
    b = a + a
    nxt = build_next_with_limit(b, L)
    m = len(b)
    INF = 10**18
    J = [INF]*m
    for i in range(m):
        if nxt[i] < INF:
            J[i] = nxt[i] + 1
    LOG = (m).bit_length()
    up = [J[:]]
    for _ in range(1, LOG):
        prev = up[-1]
        cur = [INF]*m
        for i in range(m):
            mid = prev[i]
            cur[i] = prev[mid] if mid < INF and mid < m else INF
        up.append(cur)
    ans = INF
    for s in range(n):
        if J[s] >= INF:
            continue
        goal = s + n - 1
        pos = s
        used = 0
        for k in range(LOG-1, -1, -1):
            nxtpos = up[k][pos]
            if nxtpos < INF and nxtpos <= goal:
                used += 1 << k
                pos = nxtpos
        if J[pos] < INF:
            used += 1
            ans = min(ans, used)
    return -1 if ans >= INF else ans

def main():
    it = iter(sys.stdin.read().strip().split())
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it)); L = int(next(it))
        a = [int(next(it)) for _ in range(n)]
        out.append(str(solve_case(a, L)))
    print("\n".join(out))

if __name__ == "__main__":
    main()
