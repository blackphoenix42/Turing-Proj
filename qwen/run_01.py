import math
from collections import deque
import sys

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    index = 1
    results = []
    
    for _ in range(t):
        n = int(data[index])
        L = int(data[index + 1])
        index += 2
        a = list(map(int, data[index:index + n]))
        index += n
        
        total_gcd = 0
        for num in a:
            total_gcd = math.gcd(total_gcd, num)
        if total_gcd != 1:
            results.append("-1")
            continue
            
        if L == 1:
            valid = True
            for num in a:
                if num != 1:
                    valid = False
                    break
            if valid:
                results.append(str(n))
            else:
                results.append("-1")
            continue
        
        arr = a + a
        best = float('inf')
        
        for start in range(n):
            target = start + n
            reach = start
            segments = 0
            current_start = start
            possible = True
            
            while reach < target:
                segments += 1
                next_reach = reach
                found_progress = False
                
                for pos in range(current_start, reach + 1):
                    if pos >= target:
                        continue
                    remaining = target - pos
                    max_len = min(L, remaining)
                    current_gcd = 0
                    len_min = None
                    for length in range(1, max_len + 1):
                        current_gcd = math.gcd(current_gcd, arr[pos + length - 1])
                        if current_gcd == 1:
                            len_min = length
                            break
                    if len_min is not None:
                        next_reach = max(next_reach, pos + max_len)
                        found_progress = True
                
                if not found_progress:
                    possible = False
                    break
                    
                if next_reach <= reach:
                    possible = False
                    break
                    
                current_start = reach + 1
                reach = next_reach
                
            if possible and reach >= target:
                if segments < best:
                    best = segments
                    
        if best == float('inf'):
            results.append("-1")
        else:
            results.append(str(best))
            
    print("\n".join(results))

if __name__ == "__main__":
    main()