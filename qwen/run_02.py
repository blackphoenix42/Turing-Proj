import math
from collections import defaultdict

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def solve():
    n, L = map(int, input().split())
    a = list(map(int, input().split()))
    
    # Function to compute gcd of a range [start, end] (circular)
    def range_gcd(start, end):
        if start <= end:
            current_gcd = a[start]
            for i in range(start + 1, end + 1):
                current_gcd = gcd(current_gcd, a[i])
        else:
            # Wraps around: [start, n-1] + [0, end]
            current_gcd = a[start]
            for i in range(start + 1, n):
                current_gcd = gcd(current_gcd, a[i])
            for i in range(0, end + 1):
                current_gcd = gcd(current_gcd, a[i])
        return current_gcd
    
    # Find all good segments for each starting position
    good_segments = [[] for _ in range(n)]
    
    for start in range(n):
        current_gcd = a[start]
        for length in range(1, min(L + 1, n + 1)):
            end = (start + length - 1) % n
            if length == 1:
                current_gcd = a[start]
            else:
                # Recompute gcd for each segment to be safe
                current_gcd = a[start]
                if start <= end:
                    for i in range(start + 1, end + 1):
                        current_gcd = gcd(current_gcd, a[i])
                else:
                    for i in range(start + 1, n):
                        current_gcd = gcd(current_gcd, a[i])
                    for i in range(0, end + 1):
                        current_gcd = gcd(current_gcd, a[i])
            
            if current_gcd == 1:
                good_segments[start].append(length)
            else:
                break  # If gcd != 1, longer segments starting from same position won't help
    
    # Try each starting position to see if we can cover the circle
    min_segments = float('inf')
    
    # Since it's circular, try starting from each position
    for start_pos in range(n):
        # DP: dp[i] = minimum segments to cover from start_pos to position i
        # But this is tricky with circular array, so let's use a different approach
        
        # Use DP where dp[i] represents min segments to cover [start_pos, i] optimally
        # But we need to handle the circular nature properly
        
        # Actually, let's think differently - since it's circular, 
        # we can try to find if there's a way to partition the circle
        
        # Use DP: dp[i] = minimum segments to cover positions [0, i] in a linear array
        # But we need to handle wraparound
        
        # Let's try a DP approach where we consider the circular nature
        # We'll try each possible starting point and see if we can make a valid partition
        
        def can_partition(start_idx):
            # DP: dp[i] = min segments to cover from start_idx to (start_idx + i - 1) % n
            # Actually, let's think of it as a linear array [start_idx, start_idx+1, ..., start_idx+n-1]
            # But we need to be careful about wraparound
            
            # dp[i] = min segments to cover [start_idx, start_idx + i - 1] (with wraparound)
            dp = [float('inf')] * (n + 1)
            dp[0] = 0  # 0 segments to cover 0 elements
            
            for i in range(1, n + 1):
                # Try all possible last segments ending at position (start_idx + i - 1) % n
                for length in good_segments[(start_idx + i - 1) % n]:
                    if length <= i:  # Segment of length 'length' ending at position i-1
                        seg_start = i - length
                        if dp[seg_start] != float('inf'):
                            dp[i] = min(dp[i], dp[seg_start] + 1)
            
            # But this doesn't ensure we cover the entire circle optimally
            # We need to find partitions that wrap around properly
            
            # Let's try a different approach: for each starting position,
            # find if we can make a valid circular partition starting from it
            # by trying to make jumps
            
            # Use DP on circular array - for each position, calculate min segments
            # to reach back to the starting position
            dp = [-1] * n  # dp[i] = min segments to reach position i from start_pos
            dp[start_pos] = 1  # At least one segment to start
            
            # Actually, let's reconsider the approach
            # Use DP: dp[i] = min segments to cover prefix [0..i-1] completely
            # For circular: we need to ensure the last segment connects to the first
            
            # Let's use DP where dp[i] = min segments to cover [0..i-1] linearly
            # Then check if we can connect the remaining part to close the circle
            coverage = [-1] * n  # For each position, what's the minimum segments to reach it
            
            # This is getting complex. Let me use a different approach.
            # Try each possible first segment, then solve remaining circularly
            
            # Use DP where state is position, and we try all valid segment lengths
            INF = float('inf')
            dp = [INF] * n
            # dp[i] = minimum segments to reach position i (and cover everything before it)
            
            # Start from start_pos
            for length in good_segments[start_pos]:
                end_pos = (start_pos + length - 1) % n
                dp[end_pos] = 1
            
            changed = True
            while changed:
                changed = False
                for pos in range(n):
                    if dp[pos] != INF:
                        # From pos, try to extend
                        next_start = (pos + 1) % n
                        for length in good_segments[next_start]:
                            new_end = (next_start + length - 1) % n
                            new_segments = dp[pos] + 1
                            if new_segments < dp[new_end]:
                                dp[new_end] = new_segments
                                changed = True
            
            # Check if we can complete the circle
            # If we can reach back to start_pos (after covering all positions)
            result = INF
            for pos in range(n):
                if dp[pos] != INF:
                    # Can we extend from pos+1 to reach start_pos, covering remaining?
                    start_of_last = (pos + 1) % n
                    for length in good_segments[start_of_last]:
                        end_of_last = (start_of_last + length - 1) % n
                        if end_of_last == start_pos:
                            # This means we covered the whole circle
                            total_segs = dp[pos] + 1
                            # Check if this actually covers all positions
                            covered_range = (pos + 1) % n
                            if (covered_range == start_pos and 
                                ((pos + length) % n == start_pos if length < n else True)):
                                result = min(result, total_segs)
            
            return result if result != INF else float('inf')
        
        # Actually, let me use a simpler circular DP approach
        # dp[i] = min segments to partition [0...i-1] into good segments
        # For circular: we need to consider all possible ways to wrap around
        
        # Let's use the approach: try all possible first positions and use DP
        def solve_circular():
            # For each possible starting point
            best = float('inf')
            
            # Build good segments for all positions
            all_good = []
            for i in range(n):
                good = []
                current_gcd = 0
                for length in range(1, min(L + 1, n + 1)):
                    pos = (i + length - 1) % n
                    if length == 1:
                        current_gcd = a[i]
                    else:
                        # Recalculate gcd for the segment
                        current_gcd = a[i]
                        if i <= pos:
                            for k in range(i + 1, pos + 1):
                                current_gcd = gcd(current_gcd, a[k])
                        else:
                            for k in range(i + 1, n):
                                current_gcd = gcd(current_gcd, a[k])
                            for k in range(0, pos + 1):
                                current_gcd = gcd(current_gcd, a[k])
                    
                    if current_gcd == 1:
                        good.append(length)
                    else:
                        break
                all_good.append(good)
            
            # Try starting from each position
            for start in range(n):
                # DP: dp[i] = min segments to cover [start, start+i-1] mod n
                dp = [float('inf')] * (n + 1)
                dp[0] = 0
                
                for i in range(1, n + 1):
                    # Try ending the last segment at position (start + i - 1) % n
                    seg_end = (start + i - 1) % n
                    seg_start_idx = (start + i - 1) % n  # This is where segment starts from
                    
                    # Actually, we need to try all possible last segments ending at (start+i-1)%n
                    actual_end = (start + i - 1) % n
                    # Find which position this segment could have started from
                    for length in all_good[(start + i - length) % n if i > 0 else start]:
                        if length <= i:
                            seg_start_pos = (actual_end - length + 1) % n
                            if seg_start_pos < 0:
                                seg_start_pos += n
                            # The segment covers from seg_start_pos to actual_end
                            # This corresponds to positions in our DP array
                            seg_start_dp_idx = i - length
                            if dp[seg_start_dp_idx] != float('inf'):
                                dp[i] = min(dp[i], dp[seg_start_dp_idx] + 1)
                
                # Now check if we can close the circle properly
                if dp[n] != float('inf'):
                    best = min(best, dp[n])
            
            return best if best != float('inf') else -1
        
        # Simpler approach: use DP with circular consideration
        # For each position, calculate min segments needed to partition the circle
        # starting from that position
        
        # Build good segments
        good = [[] for _ in range(n)]
        for i in range(n):
            current_gcd = a[i]
            if current_gcd == 1:
                good[i].append(1)
            for length in range(2, min(L + 1, n + 1)):
                pos = (i + length - 1) % n
                # Calculate gcd of segment from i to pos
                seg_gcd = a[i]
                if i <= pos:
                    for k in range(i + 1, pos + 1):
                        seg_gcd = gcd(seg_gcd, a[k])
                else:
                    for k in range(i + 1, n):
                        seg_gcd = gcd(seg_gcd, a[k])
                    for k in range(0, pos + 1):
                        seg_gcd = gcd(seg_gcd, a[k])
                
                if seg_gcd == 1:
                    good[i].append(length)
                else:
                    break
        
        # Now, for each starting position, use DP to see if we can cover the circle
        result = float('inf')
        
        for start in range(n):
            # DP: dp[i] = min segments to cover from start to position that is i steps away
            dp = [-1] * n  # position -> min segments to reach and cover up to that segment's end
            # Actually: dp[i] = min segments to partition array such that last segment ends at position i
            
            # Use DP where dp[i] = min segments to partition [start, start+i-1] (circular)
            dp_len = [float('inf')] * (n + 1)  # dp_len[j] = min segments to cover j positions starting from 'start'
            dp_len[0] = 0
            
            for j in range(1, n + 1):
                # Ending position in original array: (start + j - 1) % n
                end_pos = (start + j - 1) % n
                
                # Try each possible length of the last segment ending at end_pos
                # The segment could have started at various positions
                for length in range(1, min(L + 1, j + 1)):
                    seg_start_idx = j - length  # In our linear DP array
                    seg_start_pos = (start + seg_start_idx) % n  # In original circular array
                    
                    # Check if segment from seg_start_pos with given length is good
                    is_good = False
                    test_gcd = a[seg_start_pos]
                    for k in range(1, length):
                        next_pos = (seg_start_pos + k) % n
                        test_gcd = gcd(test_gcd, a[next_pos])
                    
                    if test_gcd == 1 and length <= L:
                        if dp_len[seg_start_idx] != float('inf'):
                            dp_len[j] = min(dp_len[j], dp_len[seg_start_idx] + 1)
            
            if dp_len[n] != float('inf'):
                result = min(result, dp_len[n])
        
        return result if result != float('inf') else -1
    
    result = solve()
    print(result if result != float('inf') else -1)

def solve():
    n, L = map(int, input().split())
    a = list(map(int, input().split()))
    
    # Find all good segments
    good = [[] for _ in range(n)]
    for i in range(n):
        current_gcd = a[i]
        if current_gcd == 1:
            good[i].append(1)
        for length in range(2, min(L + 1, n + 1)):
            # Calculate gcd of segment starting at i with length 'length'
            seg_gcd = a[i]
            valid = True
            for k in range(1, length):
                pos = (i + k) % n
                seg_gcd = gcd(seg_gcd, a[pos])
                if seg_gcd == 1:
                    break
            # Recalculate properly
            seg_gcd = a[i]
            for k in range(1, length):
                pos = (i + k) % n
                seg_gcd = gcd(seg_gcd, a[pos])
            
            if seg_gcd == 1:
                good[i].append(length)
            else:
                break  # No point checking longer segments from same start
    
    # DP approach: try each starting position
    INF = float('inf')
    min_total = INF
    
    for start_pos in range(n):
        # dp[i] = min segments to cover positions [start_pos, start_pos + i - 1] circularly
        dp = [INF] * (n + 1)
        dp[0] = 0
        
        for i in range(1, n + 1):
            # Position we're ending at: (start_pos + i - 1) % n
            end_pos = (start_pos + i - 1) % n
            
            # Try all possible lengths of the last segment that ends at end_pos
            for seg_len in good[(end_pos - seg_len + 1) % n if seg_len > 0 else 0]:
                # Actually, we need to find segments that end at end_pos
                # If last segment has length seg_len and ends at end_pos,
                # it starts at start_of_last_seg = (end_pos - seg_len + 1) % n
                start_of_last_seg = (end_pos - seg_len + 1) % n
                if start_of_last_seg < 0:
                    start_of_last_seg += n
                    
                # This segment covers from start_of_last_seg to end_pos
                # In our DP, this means we covered (start_pos + i - seg_len) to (start_pos + i - 1)
                # So the DP index for where this segment starts is (i - seg_len)
                seg_start_dp_idx = i - seg_len
                
                if 0 <= seg_start_dp_idx < i and dp[seg_start_dp_idx] != INF:
                    dp[i] = min(dp[i], dp[seg_start_dp_idx] + 1)
        
        if dp[n] != INF:
            min_total = min(min_total, dp[n])
    
    return min_total if min_total != INF else -1


def main():
    t = int(input())
    for _ in range(t):
        n, L = map(int, input().split())
        a = list(map(int, input().split()))
        
        # Find all good segments
        good = [[] for _ in range(n)]
        for i in range(n):
            for length in range(1, min(L + 1, n + 1)):
                seg_gcd = 0
                for k in range(length):
                    pos = (i + k) % n
                    if k == 0:
                        seg_gcd = a[pos]
                    else:
                        seg_gcd = gcd(seg_gcd, a[pos])
                
                if seg_gcd == 1:
                    good[i].append(length)
                else:
                    break  # Longer segments from same start won't be good
        
        # DP: for circular covering, try all possible starting points
        INF = float('inf')
        result = INF
        
        for start in range(n):
            # dp[i] = min segments to cover exactly i positions starting from 'start'
            dp = [INF] * (n + 1)
            dp[0] = 0
            
            for i in range(1, n + 1):
                # We want to cover i positions: [start, start+1, ..., start+i-1] (mod n)
                # Try all possible last segments
                for seg_len in range(1, min(L + 1, i + 1)):
                    # Last segment covers from (start + i - seg_len) to (start + i - 1)
                    last_seg_start = (start + i - seg_len) % n
                    # Check if this segment is in our good list
                    if seg_len in good[last_seg_start]:
                        prev_pos = i - seg_len
                        if dp[prev_pos] != INF:
                            dp[i] = min(dp[i], dp[prev_pos] + 1)
            
            if dp[n] != INF:
                result = min(result, dp[n])
        
        print(result if result != INF else -1)

main()