import heapq

def solution(data, queries):
    # Transform the list into a heap in-place
    # Time: O(N)
    heapq.heapify(data)
    
    results = []
    
    for query in queries:
        op_type = query[0]
        
        if op_type == 'find':
            # We need at least 3 elements to find the 3rd minimum
            if len(data) < 3:
                results.append(-1)
            else:
                # Pop the top 3 smallest elements
                first = heapq.heappop(data)
                second = heapq.heappop(data)
                third = heapq.heappop(data)
                
                # The third element popped is our answer
                results.append(third)
                
                # Push them back to restore the heap's state for future queries
                # Order of push doesn't strictly matter for correctness, 
                # but pushing in reverse order of pop is slightly cleaner conceptually.
                heapq.heappush(data, first)
                heapq.heappush(data, second)
                heapq.heappush(data, third)
                
        elif op_type == 'delete':
            k = query[1]
            
            # Ensure we have enough elements to delete the k-th one
            if len(data) >= k:
                temp_storage = []
                
                # Pop the first k elements
                for _ in range(k):
                    temp_storage.append(heapq.heappop(data))
                
                # The last element in temp_storage is the k-th min.
                # We remove it from our temporary list so it isn't added back.
                temp_storage.pop()
                
                # Push the remaining k-1 elements back into the heap
                for val in temp_storage:
                    heapq.heappush(data, val)
                    
    return results