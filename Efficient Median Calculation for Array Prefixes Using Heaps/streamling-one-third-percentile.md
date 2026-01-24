# Streaming 1/3 Percentile (Dynamic Rank Finding)

**Problem Statement:**
You are given a list of integers `numbers`. For every prefix of the list `numbers[0..k]`, determine the element that would be at index `floor(k/3)` if that prefix were sorted in ascending order. Return these values as a list.

**Constraints:**
*   $1 \le n \le 100,000$
*   Values are between -100,000 and 100,000.
*   Time complexity should be roughly $O(N \log N)$ to handle the input size.

**Approach:**
Since we need to maintain the relative order of elements as new numbers arrive, and we specifically need to access the element at the $\approx \frac{1}{3}$ position, we can use the **Two Heaps** pattern (similar to finding the median in a data stream).

1.  **Partitioning:** We divide the numbers seen so far into two sets:
    *   **Left Set (Max Heap):** Stores the smallest $\lfloor \frac{k}{3} \rfloor + 1$ elements. Because we need the largest of these "small" numbers to identify the boundary, we use a Max Heap (simulated in Python using a Min Heap with negated values).
    *   **Right Set (Min Heap):** Stores the remaining larger elements.

2.  **Balancing Invariant:**
    *   All elements in the Left Set must be smaller than or equal to all elements in the Right Set.
    *   The size of the Left Set must exactly equal $\lfloor \frac{k}{3} \rfloor + 1$ at step $k$.

3.  **Process:**
    For each new number:
    *   Add it to the Left Heap initially.
    *   Ensure the value order property: if the largest in Left is greater than the smallest in Right, swap them.
    *   Ensure the size property: move elements between heaps until the Left Heap has the required size.
    *   The answer for the current step is the root of the Left Heap (the Max).

**Complexity Analysis:**
*   **Time Complexity:** $O(N \log N)$. We iterate through the list once. In every iteration, we perform heap pushes and pops. Since the heap size grows up to $N$, each operation takes $O(\log N)$.
*   **Space Complexity:** $O(N)$. We store every element from the input list across the two heaps.