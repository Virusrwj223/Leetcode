"""
TRAPPING RAIN WATER — REVIEW

1. INITIAL INTUITION: COMBINE SMALLER SUBPROBLEMS

   Base case:
       vol(i) = volume of water for one block

   Proposed recurrence:
       max(vol(i), vol(i) + vol(j)), 0 < j < i < n

   This failed because the volume of smaller subarrays cannot simply
   be combined. Introducing a new wall can create additional trapped
   water above previously considered blocks.


2. REFINED INTUITION: COMPUTE VOLUME USING TWO BOUNDARIES

   Initially, I considered the two adjacent walls:

       vol(i) = min(height[i-1], height[i+1]) * 1

   However, the water level is not the water volume. The height of
   the block itself must be subtracted. Also, the boundaries need
   not be adjacent.

   This led to my revised formula:

       V(i, j) = max(
           min(max(height[0 ... j]), height[i]) - height[j+1],
           0
       )

       0 < i < n, 0 <= j < i

   Given a right wall i:
       - max(height[0 ... j]) identifies the tallest left wall.
       - min(...) determines the water level above block j+1.
       - Subtract height[j+1] to obtain the trapped volume.


3. DETERMINE THE CORRECT AGGREGATION

   Treat i as the row and j as the column of a table.

   My successive attempts were:

       a. Sum all entries:
          Double counts water above the same block.

       b. Take the maximum of all entries:
          Accounts for only one block.

       c. Sum the last row:
          Assumes the last wall is the optimal right wall.

       d. Take the maximum row sum:
          Assumes all blocks share the same optimal right wall.

       e. Take the running maximum of each column, then the
          maximum row sum:
          Correct, because each block has its own optimal right wall.

   Therefore, my recurrence became:

       D(i, j) = max(D(i-1, j), V(i, j))

       Answer = max_i(sum_j(D(i, j)))

   Since each column is monotonically non-decreasing across rows:

       Answer = sum_j(D(n-1, j))

   Maintaining max(height[0 ... j]) incrementally reduced the
   complexity from O(n^3) to O(n^2).


4. OPTIMISATION: REVERSE THE PERSPECTIVE

   Original intuition:
       Given right wall i, compute the water volume above every
       preceding block j+1.

   Revised intuition:
       Given block j+1, identify the right wall i that maximises
       its water volume.

   Starting from my existing formula:

       max_i(V(i, j))
         = max_i(max(
               min(max(height[0 ... j]), height[i]) - height[j+1],
               0
           ))

   For fixed j, max(height[0 ... j]) and height[j+1] are constants.
   The expression is monotonically non-decreasing in height[i].

   Hence, instead of evaluating every i and taking the maximum,
   directly choose the maximum height[i]:

       max_i(V(i, j))
         = max(
               min(max(height[0 ... j]), max(height[j+1 ... n-1]))
               - height[j+1],
               0
           )

   The left and right maxima can be computed incrementally:

       L(j) = max(L(j-1), height[j])
       R(j) = max(R(j+1), height[j])

   Final formulation:

       Answer = sum_j(max(min(L(j), R(j+1)) - height[j+1], 0))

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
