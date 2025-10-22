import math
import sys

def build_sparse_table(arr):
    n = len(arr)
    if n == 0:
        return []
    logn = (n).bit_length()
    st = [[0] * n for _ in range(logn)]
    st[0] = arr[:]
    
    for j in range(1, logn):
        step = 1 << (j - 1)
        for i in range(n - (1 << j) + 1):
            st[j][i] = math.gcd(st[j-1][i], st[j-1][i + step])
    return st

def query_gcd(st, l, r):
    if l > r:
        return 0
    length = r - l + 1
    j = length.bit_length() - 1
    if j < 0:
        return 0
    g1 = st[j][l]
    g2 = st[j][r - (1 << j) + 1]
    return math.gcd(g1, g2)

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    index = 1
    results = []
    for _ in range(t):
        n = int(data[index]); L = int(data[index+1]); index += 2
        a = list(map(int, data[index:index+n]))
        index += n
        
        global_gcd = 0
        for num in a:
            global_gcd = math.gcd(global_gcd, num)
        if global_gcd != 1:
            results.append("-1")
            continue
            
        if L == 1:
            if all(x == 1 for x in a):
                results.append(str(n))
            else:
                results.append("-1")
            continue
        
        a_extended = a + a
        st_table = build_sparse_table(a_extended)
        min_len = [10**9] * n
        
        for i in range(n):
            low, high = 1, L
            ans = 10**9
            while low <= high:
                mid = (low + high) // 2
                j = i + mid - 1
                g = query_gcd(st_table, i, j)
                if g == 1:
                    ans = mid
                    high = mid - 1
                else:
                    low = mid + 1
            min_len[i] = ans
        
        all_invalid = True
        for i in range(n):
            if min_len[i] <= L:
                all_invalid = False
                break
        if all_invalid:
            results.append("-1")
            continue
        
        best_ans = 10**9
        for start in range(n):
            current = start
            covered = 0
            count = 0
            valid = True
            while covered < n:
                max_jump = min(L, n - covered)
                if min_len[current] > max_jump:
                    valid = False
                    break
                covered += max_jump
                count += 1
                current = (current + max_jump) % n
            if valid:
                if count < best_ans:
                    best_ans = count
        
        if best_ans == 10**9:
            results.append("-1")
        else:
            results.append(str(best_ans))
    
    print("\n".join(results))

if __name__ == "__main__":
    main()