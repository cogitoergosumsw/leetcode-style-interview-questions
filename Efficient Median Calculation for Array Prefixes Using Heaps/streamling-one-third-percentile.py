import heapq

def solution(numbers):
    # 'left_heap' stores the smallest portion of numbers.
    # We use a max-heap (storing negative values) to access the largest of the small numbers.
    left_heap = [] 
    
    # 'right_heap' stores the largest portion of numbers.
    # We use a standard min-heap to access the smallest of the large numbers.
    right_heap = []
    
    result = []
    
    # Iterate through the numbers, tracking the current count 'k' (1-based index)
    for k, num in enumerate(numbers, 1):
        
        # Calculate the required size of the left heap.
        # Index needed is floor(k/3), so size is index + 1.
        target_left_size = (k // 3) + 1
        
        # Step 1: Add new number to left heap (negate for max-heap simulation)
        heapq.heappush(left_heap, -num)
        
        # Step 2: Maintain Order Property (Max of Left <= Min of Right)
        # If the largest item in Left is greater than the smallest in Right, swap them.
        if right_heap and (-left_heap[0] > right_heap[0]):
            val_from_left = -heapq.heappop(left_heap)
            val_from_right = heapq.heappop(right_heap)
            
            heapq.heappush(right_heap, val_from_left)
            heapq.heappush(left_heap, -val_from_right)
            
        # Step 3: Maintain Size Property
        # If Left is too big, move max element to Right
        while len(left_heap) > target_left_size:
            val = -heapq.heappop(left_heap)
            heapq.heappush(right_heap, val)
            
        # If Left is too small, move min element from Right to Left
        while len(left_heap) < target_left_size:
            val = heapq.heappop(right_heap)
            heapq.heappush(left_heap, -val)
            
        # The answer is the top of the Left Max Heap (un-negate it)
        result.append(-left_heap[0])
        
    return result