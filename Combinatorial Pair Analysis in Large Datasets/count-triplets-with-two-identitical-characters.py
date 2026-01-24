from collections import Counter

def solution(s):
    n = len(s)
    # Step 1: Count frequency of each character. 
    # This takes O(N) time.
    counts = Counter(s)
    
    total_ways = 0
    
    # Step 2: Iterate through each unique character found
    for count in counts.values():
        # We need at least 2 of the same character to form a pair
        if count >= 2:
            # Calculate ways to pick exactly 2 of this character (Combinations: C(count, 2))
            # Formula: count * (count - 1) / 2
            ways_to_pick_pair = (count * (count - 1)) // 2
            
            # Calculate ways to pick 1 character that is DIFFERENT
            ways_to_pick_other = n - count
            
            # Add the combinations for this specific character to the total
            total_ways += ways_to_pick_pair * ways_to_pick_other
            
    return total_ways