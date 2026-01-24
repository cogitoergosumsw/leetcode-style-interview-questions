import heapq

def solution(operations):
    # List to function as our heap
    # Python's heapq is a min-heap, so we store negative values to simulate a max-heap
    max_heap = []
    result = []
    
    for op_type, val in operations:
        if op_type == 'Add':
            # Push the negative value. 
            # Example: To store 10, we push -10. -10 is smaller than -3, so -10 floats to top.
            heapq.heappush(max_heap, -val)
            
        elif op_type == 'Max':
            # The top of the heap is the smallest value (most negative).
            # We negate it to get the original positive max value.
            result.append(-max_heap[0])
            
        elif op_type == 'RemoveMax':
            # Pop the smallest value (most negative), which effectively removes the max.
            heapq.heappop(max_heap)
            
    return result