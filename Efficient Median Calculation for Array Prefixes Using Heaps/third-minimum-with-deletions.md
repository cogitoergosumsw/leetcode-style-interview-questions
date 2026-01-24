# Third Minimum with Deletions

**Problem Statement:**
You are given a list of unique integers `data` and a list of `queries`.
*   `['delete', k]`: Remove the $k$-th smallest number from the list (where $1 \le k \le 5$).
*   `['find']`: Return the 3rd smallest number in the current list. If fewer than 3 elements exist, return -1.

**Constraints:**
*   $1 \le len(data) \le 10^6$
*   $1 \le len(queries) \le 10^6$
*   For delete operations, $k$ is always small ($k \le 5$).
*   `data` contains no duplicates.

**Approach:**
Since we need to constantly access and remove the smallest elements, and the number of elements we interact with per query is very small ($k \le 5$), a **Min-Heap** is the optimal data structure.

1.  **Initialization:** Convert the list `data` into a Min-Heap. This costs $O(N)$.
2.  **Processing Queries:**
    *   **Find:** To find the 3rd minimum, we cannot simply index a heap. We must `pop` the top 3 elements to see them, record the 3rd one, and then `push` all of them back into the heap to restore the state.
    *   **Delete k:** To delete the $k$-th minimum, we `pop` $k$ elements. We discard the $k$-th one (the last one popped) and `push` the other $k-1$ elements back into the heap.
3.  **Efficiency:** Because $k$ is capped at 5, we perform at most 5 pops and 5 pushes per query. This makes each query $O(\log N)$, which is efficient enough for $10^6$ queries.
   
**Complexity Analysis:**
*   **Time Complexity:** $O(N + Q \log N)$
    *   $O(N)$ to heapify the initial data.
    *   $O(Q \log N)$ for processing queries. Since $k$ is a small constant ($\le 5$), the number of heap operations per query is constant. Each heap operation is $O(\log N)$.
*   **Space Complexity:** $O(N)$ to store the heap. The `temp_storage` list uses negligible $O(1)$ space (max 5 items).