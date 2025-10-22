import sys, math

MAXN = 200 

def shortest_good_lengths(a, L):
    n = len(a)
    b = a + a
    m = 2 * n
    INF = 10**18
    nxtEnd = [INF] * m
    for i in range(m):
        g = 0
        for k in range(L):  
            if i + k >= m: break
            g = math.gcd(g, b[i + k])
            if g == 1:
                nxtEnd[i] = i + k
                break
    return nxtEnd

def solve_case(a, L):
    n = len(a)
    if n > MAXN:
        return "-1"  

    b = a + a
    m = 2 * n
    INF = 10**18

    nxtEnd = shortest_good_lengths(a, L)
    J = [INF] * m
    for i in range(m):
        if nxtEnd[i] < INF:
            J[i] = nxtEnd[i] + 1  

    ans = INF
    for s in range(n):
        if J[s] >= INF:
            continue
        goal = s + n - 1
        pos = s
        used = 0
        while pos <= goal and J[pos] < INF:
            used += 1
            pos = J[pos]
        if pos > goal:
            ans = min(ans, used)

    return str(-1 if ans >= INF else ans)

def main():
    it = iter(sys.stdin.read().strip().split())
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it)); L = int(next(it))
        a = [int(next(it)) for _ in range(n)]
        out.append(solve_case(a, L))
    print("\n".join(out))

if __name__ == "__main__":
    main()
