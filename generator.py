import sys, random, math

def rnd_array(n, lo=1, hi=10**9):
    return [random.randint(lo, hi) for _ in range(n)]

def primes_up_to(m=200000):
    sieve = bytearray(b"\x01")*(m+1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, int(m**0.5)+1):
        if sieve[p]:
            step = p
            start = p*p
            sieve[start::step] = b"\x00"*(((m-start)//step)+1)
    return [i for i in range(2, m+1) if sieve[i]]

P = primes_up_to(200000)

def make_case(n, kind, maxv):
    L_choices = [1, 2, max(1, n//3), max(1, n//2), max(1, (2*n)//3), n-2, n-1]
    L = random.choice([x for x in L_choices if 1 <= x < n])

    if kind == "uniform_random":
        a = rnd_array(n, 1, maxv)

    elif kind == "all_even": 
        a = [2*random.randint(1, max(1, maxv//2)) for _ in range(n)]

    elif kind == "many_ones": 
        a = [1 if random.random() < 0.5 else random.randint(2, maxv) for _ in range(n)]

    elif kind == "coprime_pairs":
        a = []
        for _ in range(n):
            # pick two random coprime numbers
            while True:
                x = random.randint(2, maxv)
                y = random.randint(2, maxv)
                if math.gcd(x, y) == 1:
                    a.append(x if random.random() < 0.5 else y)
                    break

    elif kind == "prime_cycle":  # cycle of random primes
        a = [random.choice(P) for _ in range(n)]

    elif kind == "no_gcd1_windows":  # locally hard: force gcd>1 on windows up to some length
        # Build from a base prime p so short windows tend to keep gcd>1
        p = random.choice(P[:5000])
        a = [p * random.randint(1, maxv//max(1,p)) for _ in range(n)]
        # sprinkle some noise but try to keep most small windows non-1 gcd
        for i in range(n):
            if random.random() < 0.15:
                a[i] = random.randint(1, maxv)

    elif kind == "wrap_sensitive":  # structure that only works when segments wrap cleverly
        k = random.randint(1, n-1)
        bad = [2*random.randint(1, max(1, maxv//2)) for _ in range(k)]
        good = [random.choice(P) for _ in range(n-k)]
        a = bad + good
        random.shuffle(a)

    elif kind == "large_values": 
        a = rnd_array(n, max(1, maxv-10**6), maxv)

    else:
        a = rnd_array(n, 1, maxv)

    return n, L, a

def main():
    t  = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    mn = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    mx = int(sys.argv[3]) if len(sys.argv) > 3 else 50
    mv = int(sys.argv[4]) if len(sys.argv) > 4 else 10**9
    sd = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    random.seed(sd)

    kinds = [
        "uniform_random",
        "all_even",
        "many_ones",
        "coprime_pairs",
        "prime_cycle",
        "no_gcd1_windows",
        "wrap_sensitive",
        "large_values",
    ]

    print(t)
    for _ in range(t):
        n = random.randint(mn, mx)
        kind = random.choice(kinds)
        n, L, a = make_case(n, kind, mv)

        if random.random() < 0.2: L = 1
        if random.random() < 0.2: L = n-1

        L = min(max(1, L), n-1)

        print(n, L)
        print(*a)

if __name__ == "__main__":
    main()
