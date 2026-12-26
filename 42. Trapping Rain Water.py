"""
TRAPPING RAIN WATER — REVIEW

1. INITIAL INTUITION: COMBINE SMALLER SUBPROBLEMS

   I initially tried to derive the total water volume by combining
   the volumes of smaller subarrays.

   However, water trapped in a subarray depends on walls outside it.
   For example, [3, 0] and [3] individually trap no water, but
   combining them into [3, 0, 3] traps 3 units.

   Therefore, volume alone is insufficient as a subproblem state.

2. REFINED INTUITION: FIX A RIGHT WALL

   Given a right wall i, determine how much water can be held above
   each preceding block j+1.

   Choose the tallest wall to the left of block j+1:

       L(j) = max(h[k] for 0 <= k <= j)

   The shorter of the two walls determines the water level.
   Subtract the height of the block itself to obtain the volume:

       V(i, j) = max(min(L(j), h[i]) - h[j+1], 0)

3. CORRECT AGGREGATION: FIX THE VOLUME ABOVE EACH BLOCK

   Different right walls can produce different estimates of water
   above the same block.

   - Summing all estimates double counts water above the same block.
   - Taking the maximum row sum incorrectly assumes that every block
     shares a common right wall.

   Instead, retain the maximum volume for each individual block:

       D(i, j) = max(D(i-1, j), V(i, j))
       Answer = sum(D(n-1, j) for 0 <= j < n-1)

   Maintaining L(j) incrementally gives an O(n^2) solution.

4. OPTIMISATION: REVERSE THE PERSPECTIVE

   Original question:
       Given a right wall, how much water can each block hold?

   Revised question:
       Given a block, which right wall maximises its water volume?

   For a fixed j, both L(j) and h[j+1] are constant.
   Since V(i, j) is monotonically non-decreasing in h[i], only the
   tallest right wall needs to be considered.

       R(j+1) = max(h[i] for j < i < n)

       V(j) = max(min(L(j), R(j+1)) - h[j+1], 0)
       Answer = sum(V(j) for 0 <= j < n-1)

   Both maxima can be computed incrementally:

       L(j) = max(L(j-1), h[j])
       R(j) = max(R(j+1), h[j])

   Complexity: O(n) time, O(n) space.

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
