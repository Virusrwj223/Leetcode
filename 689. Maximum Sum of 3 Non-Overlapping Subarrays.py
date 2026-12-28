"""
689. Maximum Sum of 3 Non-Overlapping Subarrays

1. Initial intuition
   - Precompute the sum of every block of length k using a sliding window.
   - Since I need to maximise the sum of three blocks, I thought of
     maximising the first two blocks and finding the optimal third block
     within the remaining boundary.
   - The problem is that globally maximising the first two blocks may
     restrict or eliminate the choices available for the third block.
   - I also considered reversing the array to handle lexicographical
     ordering, which turned out to be unnecessary.

2. Key insight
   - Instead of fixing the first two blocks, fix the middle block.
   - This divides the problem into two independent subproblems:
       a. Find the maximum eligible block to the left.
       b. Find the maximum eligible block to the right.
   - Since the middle block separates both regions, the optimal choices
     on either side cannot interfere with each other.
   - Enumerate every possible middle block to obtain the global optimum.

3. Visualisation
   - Consider the following precomputed block sums, with k = 2.

     Index:      0    1    2    3    4    5
     sums:       5    6    3    2  100   99
     left:       -    -    5    6    6    6
     right:    100  100  100   99    -    -

   - Each column represents a possible middle block.
   - Take the maximum column sum among valid columns.
   - Relative to k = 1, shift the left maximums right by k - 1
     and the right maximums left by k - 1 to prevent overlaps.

4. DP recurrence
   - sums[i]  = sum of the block starting at i.
   - left[i]  = maximum block sum with starting index <= i - k.
   - right[i] = maximum block sum with starting index >= i + k.

   - As the middle block moves one position, only one additional
     candidate becomes eligible in the direction of traversal.

     left[i]  = max(left[i - 1], sums[i - k])
     right[i] = max(right[i + 1], sums[i + k])

   - Compute left from left to right and right from right to left.
   - Store the corresponding starting indices alongside the sums.

5. Lexicographical ordering
   - Left traversal: update on > to retain the earlier index on ties.
   - Right traversal: update on >= to replace the later index on ties.
   - Final traversal: update on > to retain the earlier optimal column.

   - Why is retaining the earlier column sufficient?
     The optimal left index is monotonically non-decreasing as the
     middle index increases. A later column can never have a smaller
     left index. If the left indices are equal, the earlier middle
     index wins.

6. Problem-solving takeaway
   - I was initially thinking sequentially about selecting the blocks.
   - When multiple decisions constrain one another, consider fixing
     the decision that makes the remaining decisions independent.
   - Visualising the problem as a table helped me derive the recurrence
     naturally by observing what changes between adjacent columns.
   - Separate the optimisation problem from tie-breaking requirements
     to avoid introducing unnecessary complexity early.

7. Complexity
   - Time:  O(n)
   - Space: O(n)
"""

class Solution:
    def maxSumOfThreeSubarrays(self, nums: list[int], k: int) -> list[int]:
        #pre-computes
        n = len(nums) - k + 1
        sums = [0] * n
        left = [None] * n
        right = [None] * n

        sums[0] = sum(nums[:k])

        for i in range(1, n):
            sums[i] = sums[i - 1] - nums[i - 1] + nums[i + k - 1]

        for i in range(k, n):
            if i == k or sums[i - k] > sums[left[i - 1]]:
                left[i] = i - k
            else:
                left[i] = left[i - 1]

        for i in range(n - k - 1, -1, -1):
            if i == n - k - 1 or sums[i + k] >= sums[right[i + 1]]:
                right[i] = i + k
            else:
                right[i] = right[i + 1]

        # take sum
        max_sum = 0
        result = None
        for i in range(n):
            if left[i] == None or right[i] == None:
                continue
            if sums[i] + sums[left[i]] + sums[right[i]] > max_sum:
                max_sum = sums[i] + sums[left[i]] + sums[right[i]]
                result = [left[i], i, right[i]]
        return result
