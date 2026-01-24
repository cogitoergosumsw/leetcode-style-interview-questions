## Problem Statement:
You are given a string `s` of `n` lowercase alphabetic characters. Determine the total number of ways to select three distinct indices $(i, j, k)$ such that the characters at these indices form a set containing exactly two identical characters and one different character (e.g., 'a', 'a', 'b').

### Constraints:
*   $3 \le n \le 10^5$
*   Result should be an integer count.

### Approach:
Instead of iterating through triplets (which would be $O(N^3)$ and too slow), we can use combinatorics based on character frequencies.

1.  **Count Frequencies:** Calculate how many times each character appears in the string.
2.  **Calculate Combinations:** For a set of 3 characters to have the pattern (X, X, Y):
    *   We must choose **2** instances of character type X.
    *   We must choose **1** instance of character type Y (where Y is any character other than X).
3.  **Formula:**
    For every character `char` with frequency `count`:
    *   Ways to pick two of `char` = $\frac{count \times (count - 1)}{2}$
    *   Ways to pick one non-`char` = $(Total Length - count)$
    *   Multiply these two values to get the combinations where `char` is the duplicated element.
4.  **Summation:** Sum these values for all unique characters in the string.

### Complexity Analysis

*   **Time Complexity:** $O(N)$, where $N$ is the length of string $s$. We iterate through the string once to build the frequency map, and then iterate through the map (which has a maximum size of 26 for lowercase English letters).
*   **Space Complexity:** $O(1)$ (specifically $O(26)$), as the storage for the frequency map is bounded by the fixed size of the alphabet, regardless of the input string length.