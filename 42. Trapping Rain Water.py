"""
TRAPPING RAIN WATER — REVIEW


1. INITIAL INTUITION: COMBINE SMALLER SUBPROBLEMS

   My initial approach was to formulate the problem using dynamic
   programming, starting with the volume of water for a single block.

   Base case:
       vol(i) = volume of water for one block

   Proposed recurrence:
       max(vol(i), vol(i) + vol(j)), 0 < j < i < n

   The intuition was that the optimal volume for a larger region
   could be obtained by combining the volumes of smaller regions.

   However, consider:

       height = [3, 0, 3]

   Individually, [3, 0] and [3] trap no water. Combining them,
   however, produces 3 units of trapped water.

   This demonstrates that the volume of a smaller region alone
   does not capture all the information necessary to extend it.
   Introducing a new wall can change the volume of water above
   previously processed blocks.

   Lesson:
       Before formulating a recurrence, determine whether the
       subproblem state contains enough information to construct
       the solution to a larger problem.


2. REFINED INTUITION: DETERMINE WATER VOLUME USING TWO BOUNDARIES

   I then shifted from combining volumes of subarrays to calculating
   the volume of water trapped using a left and right wall.

   My initial formula for a single block was:

       vol(i) = min(height[i-1], height[i+1]) * 1

   My proposed recurrence for extending the region was:

       vol(i) = max(
           vol(i),
           min(height[j-1], height[i+1]) * (i-j)
       )

   However, there were two problems:

       a. The shorter wall determines the water level, not volume.
          The space occupied by the intermediate blocks must be
          subtracted.

       b. The optimal left and right walls are not necessarily
          adjacent to the block receiving water.

   I subsequently attempted to identify the left wall using the
   greatest preceding height that was <= the right wall's height.

   However, consider:

       height = [3, 0, 2]

   Restricting the left wall to heights <= 2 excludes the height-3
   wall, even though it is a perfectly valid boundary.

   There is no need to restrict the height of the left wall since
   taking the minimum of the two walls already accounts for this.

   This led to my revised formula:

       V(i, j) = max(
           min(max(height[0 ... j]), height[i]) - height[j+1],
           0
       )

       0 < i < n, 0 <= j < i

   Interpretation:

       i   = right wall
       j   = end of the region from which the left wall is chosen
       j+1 = block above which water is being measured

   For a given right wall i:

       a. max(height[0 ... j])
          Identifies the tallest available left wall.

       b. min(max(height[0 ... j]), height[i])
          Determines the maximum water level.

       c. Subtract height[j+1]
          Removes the space occupied by the block itself.

       d. max(..., 0)
          Ensures that the water volume cannot be negative.

   Since every block has width 1, the resulting water depth is
   numerically equal to the volume of water above that block.

   Lesson:
       Translate the physical constraints of the problem directly
       into mathematical operations. Avoid unnecessary restrictions
       that are already enforced by the expression.


3. REPRESENT THE PROBLEM AS A TWO-DIMENSIONAL TABLE

   Given my formula:

       V(i, j) = max(
           min(max(height[0 ... j]), height[i]) - height[j+1],
           0
       )

   I realised that the relationship between the left and right
   boundaries could be represented as a two-dimensional table.

       Row i:
           Represents a possible right wall.

       Column j:
           Represents a possible left-wall region and, consequently,
           the particular block j+1 receiving water.

       Cell V(i, j):
           The amount of water above block j+1 when using i as
           the right wall and the tallest wall in height[0 ... j]
           as the left wall.

   Example:

       height = [2, 2, 0, 2, 0, 1]

       i/j |  0   1   2   3   4  | Row sum
       -------------------------------------
        1  |  0   -   -   -   -  |    0
        2  |  0   0   -   -   -  |    0
        3  |  0   2   0   -   -  |    2
        4  |  0   0   0   0   -  |    0
        5  |  0   1   0   1   0  |    2

   Having constructed this table, the remaining question was:
   How should its entries be aggregated?


   ATTEMPT A: SUM ALL ENTRIES

       Answer = sum_i(sum_j(V(i, j)))

   Incorrect because different rows can describe water above the
   same block.

   For example, V(3, 1) and V(5, 1) both describe water above
   block 2, using different right walls.

   Summing them would double count some of the same water.


   ATTEMPT B: TAKE THE MAXIMUM OF ALL ENTRIES

       Answer = max_i(max_j(V(i, j)))

   Incorrect because this only identifies the largest volume of
   water above any single block, rather than the total volume.


   ATTEMPT C: SUM THE LAST ROW

       Answer = sum_j(V(n-1, j))

   The intuition was that the last row considers the largest
   region of the elevation map.

   However, the last wall is not necessarily the optimal right
   boundary for previously considered blocks.

   For example:

       height = [3, 3, 0, 3, 3, 0]

   The last wall has height 0, but the earlier walls still trap
   3 units of water.


   ATTEMPT D: TAKE THE MAXIMUM ROW SUM

       Answer = max_i(sum_j(V(i, j)))

   The intuition was to choose the right wall that collectively
   traps the largest amount of water.

   However, this assumes that all blocks share a common optimal
   right wall, which is not necessarily true.

   In the example table:

       Block 2 is best bounded by right wall 3.
       Block 4 is best bounded by right wall 5.

   The maximum row sum is 2, whereas the actual answer is 3.


   ATTEMPT E: TAKE THE MAXIMUM OF EACH COLUMN

       Answer = sum_j(max_i(V(i, j)))

   This is correct because:

       - Different rows in the same column represent alternative
         right boundaries for the same block.

       - Different columns represent distinct blocks, whose water
         volumes can be added without double counting.

   I therefore proposed maintaining a running maximum for each
   column as each new row is computed.

   Base case:

       D(0, j) = 0

   Recurrence:

       D(i, j) = max(D(i-1, j), V(i, j))

       i/j |  0   1   2   3   4  | Row sum
       -------------------------------------
        1  |  0   -   -   -   -  |    0
        2  |  0   0   -   -   -  |    0
        3  |  0   2   0   -   -  |    2
        4  |  0   2   0   0   -  |    2
        5  |  0   2   0   1   0  |    3

   My proposed answer was then:

       Answer = max_i(sum_j(D(i, j)))

   However, since the running maximum of each column never decreases,
   the row sums also never decrease.

   Therefore:

       Answer = sum_j(D(n-1, j))

   Furthermore, since the recurrence only depends on the previous
   row, only one row needs to be retained in memory.

   Lesson:
       When a problem involves two interacting variables, represent
       their combinations as a table. Understand the meaning of each
       row, column and cell before deciding how to aggregate them.


4. FIRST OPTIMISATION: EXPLOIT OVERLAPPING COMPUTATIONS

   My initial implementation evaluated:

       max(height[0 ... j])

   independently for every valid pair (i, j).

   Since there are O(n^2) pairs and computing the maximum may take
   O(n) time, the overall time complexity was O(n^3).

   However, during each traversal of j, the left-wall region grows
   by exactly one block.

   Therefore, instead of recomputing:

       L(j) = max(height[0 ... j])

   I can incrementally compute:

       L(0) = height[0]
       L(j) = max(L(j-1), height[j])

   This gives the same result in O(1) time per iteration.

   Consequently, my recurrence becomes:

       D(i, j) = max(
           D(i-1, j),
           min(L(j), height[i]) - height[j+1],
           0
       )

   Complexity:

       Time:  O(n^2)
       Space: O(n)

   Lesson:
       Identify computations inside nested loops that repeatedly
       operate on overlapping ranges. Determine whether their
       results can be maintained incrementally.


5. SECOND OPTIMISATION: REVERSE THE PERSPECTIVE

   My O(n^2) intuition was:

       Given a right wall i, what is the maximum amount of water
       that can be held above each preceding block j+1?

   This required enumerating every right wall and every preceding
   block, then retaining the maximum value in each column.

   However, the table representation suggests a different question:

       Given a block j+1, which right wall i maximises the amount
       of water above it?

   Instead of constructing every row and then taking the maximum
   of each column, can I directly determine the maximum entry of
   each column?


   MATHEMATICAL DERIVATION

   My existing formulation was:

       Answer = sum_j(max_i(V(i, j)))

   where:

       V(i, j) = max(
           min(max(height[0 ... j]), height[i]) - height[j+1],
           0
       )

       j < i < n

   Fix a particular j.

   Then:

       max(height[0 ... j]) = constant
       height[j+1]          = constant
       height[i]            = variable

   Therefore, the only quantity that changes as i varies is the
   height of the right wall.

   The expression:

       max(min(L(j), height[i]) - height[j+1], 0)

   is monotonically non-decreasing in height[i].

   For example, suppose:

       L(j) = 5
       height[j+1] = 1

       height[i] | Volume
       ------------------
           1     |   0
           2     |   1
           3     |   2
           5     |   4
           7     |   4

   Increasing the height of the right wall never decreases the
   amount of water trapped.

   Consequently, I do not need to evaluate every possible right
   wall. Choosing the tallest available right wall is sufficient
   to achieve the maximum volume.

   Therefore:

       max_i(V(i, j))

         = max_i(max(
               min(max(height[0 ... j]), height[i])
               - height[j+1],
               0
           ))

         = max(
               min(
                   max(height[0 ... j]),
                   max(height[j+1 ... n-1])
               ) - height[j+1],
               0
           )

   The maximisation over i has been absorbed into the formula.

   Define:

       L(j) = max(height[0 ... j])
       R(j) = max(height[j ... n-1])

   Hence:

       Answer = sum_j(
           max(min(L(j), R(j+1)) - height[j+1], 0)
       )

       0 <= j < n-1

   Both quantities can be computed incrementally.

   Left maximum — traverse from left to right:

       L(0) = height[0]
       L(j) = max(L(j-1), height[j])

   Right maximum — traverse from right to left:

       R(n-1) = height[n-1]
       R(j) = max(R(j+1), height[j])

   Precompute the right maxima and maintain the left maximum
   while calculating the volume above each block.

   Complexity:

       Time:  O(n)
       Space: O(n)

   Lesson:
       Instead of evaluating every candidate and subsequently
       selecting the maximum, determine mathematically which
       candidate is sufficient to maximise the expression.


SUMMARY OF COMPLEXITY IMPROVEMENTS

   O(n^3):
       Evaluate every pair of boundaries and recompute the
       left maximum independently.

   O(n^2):
       Evaluate every pair of boundaries, but maintain the
       left maximum incrementally.

   O(n):
       Exploit monotonicity to directly select the optimal
       right boundary, using precomputed right maxima.


GENERAL TECHNIQUES AND PATTERNS TO REMEMBER

1. SUBPROBLEM STATE SUFFICIENCY

   Before applying dynamic programming, determine whether the
   proposed state captures all information necessary to extend
   or combine smaller subproblems.

2. MATHEMATICAL MODELLING

   Translate the problem's physical or logical constraints into
   mathematical expressions. Avoid introducing restrictions that
   are already handled by the expression.

3. TABULAR REPRESENTATION

   When an expression involves two variables, construct a table
   showing their combinations. Identify the meaning of each row,
   column and cell.

4. CORRECT AGGREGATION

   Determine whether computed values represent alternatives or
   distinct contributions.

       Alternatives:
           Take the maximum or minimum.

       Distinct, non-overlapping contributions:
           Sum them.

   Applying these operations in the wrong order can produce
   fundamentally different results.

5. ROLLING-ARRAY OPTIMISATION

   If a recurrence only depends on the previous row, retain that
   row instead of storing the entire dynamic programming table.

6. OVERLAPPING RANGE COMPUTATIONS

   Look for repeated computations over overlapping ranges.
   Maintain running maxima, minima or sums instead of repeatedly
   traversing the same elements.

7. REVERSE THE PERSPECTIVE

   Given a nested loop over (i, j), consider fixing j instead of i.
   This may expose properties or optimisations that were not
   apparent in the original formulation.

8. EXPLOIT MONOTONICITY

   Fix all but one variable and examine how the expression changes
   as that variable increases or decreases.

   If the expression is monotonic, it may be sufficient to
   evaluate an extreme candidate rather than enumerate all
   possible candidates.

9. PREFIX AND SUFFIX PRECOMPUTATION

   For repeated queries involving elements to the left or right
   of an index, consider prefix or suffix aggregates.

   Choose the traversal direction so that each new result can
   be obtained from a previously computed result in O(1) time.

10. OPTIMISE THE MATHEMATICS BEFORE THE CODE

    Do not immediately attempt to optimise nested loops through
    implementation tricks.

    First, determine whether the underlying mathematical expression
    can be simplified to eliminate unnecessary computation entirely.
"""

"""
COGNITIVE ANALYSIS — TRAPPING RAIN WATER

My problem-solving mentality:
    I rely on iterative refinement: formulate a candidate solution,
    test it, identify failures and modify it. I reason more effectively
    when abstract relationships are represented concretely through
    equations, examples or tables.

    However, I spend too much time refining an existing mental model
    rather than exploring alternative models.

Cognitive strengths:
    - Deductive reasoning once the correct abstraction is established.
    - Learning through counterexamples and iterative refinement.
    - Connecting mathematical formulations with implementations.
    - Recognising overlapping computations and incremental optimisations.

Cognitive limitations:
    - Mental anchoring: remaining attached to the initial formulation.
    - Local search bias: modifying individual components rather than
      reconsidering the overall approach.
    - Representational rigidity: not changing representations early enough.
    - Procedural bias: focusing on computation rather than the mathematical
      properties that could eliminate computation.
    - Weak metacognitive monitoring: insufficiently assessing whether
      the current reasoning process is making meaningful progress.

How to improve my cognitive ability:

    1. Cognitive flexibility:
       Deliberately approach a problem from multiple perspectives.
       Reverse variables, traversal directions and assumptions.

    2. Abstract reasoning:
       Derive the governing mathematical relationships before choosing
       an algorithmic technique.

    3. Representational fluency:
       Practise translating between equations, tables, diagrams,
       concrete examples and code.

    4. Critical reasoning:
       Actively construct counterexamples to my own hypotheses instead
       of relying on external validation.

    5. Structural reasoning:
       Identify monotonicity, invariants, independence and overlapping
       computations before optimising implementation details.

    6. Metacognitive control:
       Every 5-10 minutes, ask whether I am gaining new information
       or merely repeating variations of the same idea.
       If progress stalls, change the representation or perspective.

    7. Pattern recognition:
       After solving each problem, extract its reusable reasoning
       technique. Practise retrieving and applying it to unfamiliar
       problems rather than memorising the original solution.

    8. Reasoning efficiency:
       Practise under time constraints and measure time taken to reach
       the correct abstraction, not merely time taken to finish coding.

Core objective:
    Develop the ability to rapidly generate, evaluate and switch
    between mental models rather than exhaustively refining one.

    Think deeply when necessary, but broadly before thinking deeply.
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
