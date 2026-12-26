"""
TRAPPING RAIN WATER — REVIEW

Evolution of intuition:

1. Initially, I tried to combine the volumes of smaller subproblems.
   This failed because adding a new wall can change the amount of
   water trapped above previously processed blocks.

2. I then considered a right wall i and the maximum water it could
   trap above block j+1, using the tallest preceding left wall.

       L(j) = max(h[k] for 0 <= k <= j)
       V(i, j) = max(min(L(j), h[i]) - h[j+1], 0)

3. Summing over all (i, j) pairs caused double counting, while
   taking the maximum row sum overlooked regions with different
   right boundaries. Instead, I retained the maximum for each column.

       D(i, j) = max(D(i-1, j), V(i, j))
       Answer = sum(D(n-1, j) for 0 <= j < n-1)

   Maintaining a running left maximum reduced O(n^3) to O(n^2).

4. The key optimisation was reversing the perspective:
   Instead of fixing a right wall and evaluating every preceding block,
   fix a block and identify its optimal right wall.

   For a fixed j, V(i, j) is monotonically non-decreasing in h[i].
   Therefore, selecting the tallest right wall is sufficient.

       R(j) = max(h[k] for j <= k < n)

       Answer = sum(max(min(L(j), R(j+1)) - h[j+1], 0)
                    for 0 <= j < n-1)

5. Precompute the right maxima by traversing backwards, and maintain
   the left maximum while traversing forwards.

       L(j) = max(L(j-1), h[j])
       R(j) = max(R(j+1), h[j])

   Final complexity: O(n) time, O(n) space.

GENERAL TECHNIQUES TO REMEMBER:

- Monotonicity:
  Identify the optimal candidate without evaluating every candidate.

"""

class Solution:
    def trap(self, height: list[int]) -> int:
        vol_cache = []
        for i in range(len(height)):
            vol_cache.append(0)
        vol_cache[len(height) - 1] = height[len(height) - 1]
        for i in range(len(height) - 2, -1, -1):
            vol_cache[i] = max(height[i], vol_cache[i + 1])

        total = 0
        max_height_j = 0
        for j in range(0, len(height) - 1):
            max_height_j = max(max_height_j, height[j])
            result = min(max_height_j, vol_cache[j + 1]) - height[j + 1]
            total += max(result, 0)

        return total
