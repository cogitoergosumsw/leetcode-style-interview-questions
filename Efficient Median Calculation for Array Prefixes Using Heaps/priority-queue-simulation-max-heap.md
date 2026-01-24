**Problem Statement:**
You are given a list of operations to perform on a set of numbers:
*   `'Add', x`: Add integer `x` to the set.
*   `'Max', None`: Record the largest number currently in the set.
*   `'RemoveMax', None`: Remove the largest number from the set.

Return a list of the results from the `'Max'` operations. The input is a list of tuples, e.g., `[('Add', 10), ('Max', None)]`.
*Constraints:* $1 \le n \le 10^5$. Values are between -100 and 100.

**Approach:**
We need a data structure that allows us to access and remove the maximum element efficiently. A **Max Heap** (Priority Queue) is ideal for this.
*   **Add:** Insert into heap ($O(\log N)$).
*   **Max:** Peek at the root of the heap ($O(1)$).
*   **RemoveMax:** Pop the root of the heap ($O(\log N)$).

**Note:** Python's `heapq` library implements a **Min Heap**. To simulate a Max Heap, we negate the numbers when adding them (e.g., store `10` as `-10`). The smallest number (most negative) rises to the top, which corresponds to the original maximum value.

**Complexity Analysis:**
*   **Time Complexity:** $O(N \log N)$
    *   Iterating through $N$ operations takes $O(N)$.
    *   Heap insertions and deletions take $O(\log K)$ (where $K$ is current elements in heap).
    *   Total worst case is $O(N \log N)$.
*   **Space Complexity:** $O(N)$
    *   To store the elements in the heap.