"""
MINIMUM NUMBER OF REMOVALS TO MAKE MOUNTAIN ARRAY — REVIEW


1. INITIAL INTUITION — IDENTIFY OVERLAPPING SUBPROBLEMS

   My initial observation was that there are 2^n possible paths,
   since each element can either be retained or removed.

   Of these paths, I only need to identify one optimal path.

   Given the exponential search space and the optimisation objective,
   I considered formulating the problem using bottom-up dynamic
   programming.

   My proposed state was:

       dp[p][q]

       p = number of elements removed from the beginning
       q = number of elements removed from the end

   The intuition was that after removing p elements from the
   beginning and q elements from the end, I could reuse this state
   to determine the optimal solution after removing an additional
   a and b elements respectively.

       dp[p][q] -> dp[p+a][q+b]

   However, consider:

       nums = [1, 3, 2, 4, 1]

   The optimal solution requires removing only 2.

       [1, 3, 4, 1]

   This cannot be achieved by exclusively removing elements from
   either end of the array.

   Furthermore, if intermediate removals are permitted, p and q
   alone cannot describe which intermediate elements were retained.

   My formulation implicitly assumed that the remaining elements
   must form a contiguous subarray, whereas the problem permits
   a subsequence.

   Lesson:
       Before identifying overlapping subproblems, determine whether
       the proposed state and transitions can represent all relevant
       candidate solutions.

       Distinguish between subarrays and subsequences.


2. REFINED INTUITION — DETERMINE WHAT INFORMATION MUST BE RETAINED

   I subsequently considered processing the array from left to right.

   For each element, I have two decisions:

       a. Retain the element.
       b. Remove the element.

   Consider:

       nums = [1, 3, 2, 4, 1]

   After processing the first three elements, some possible
   histories are:

       Retained       Removed       Next element
       [1, 3, 2]         0               4
       [1, 3]            1               4
       [1, 2]            1               4

   I cannot append 4 to [1, 3, 2] while preserving the mountain
   structure because the sequence has already begun descending.

   However, I can append 4 to [1, 3] and [1, 2].

   My initial assumption was that I needed to remember every
   previously retained element to determine whether the next
   element could be retained.

   To simplify the problem, I temporarily considered only the
   strictly increasing requirement.

   Consider three previously established increasing subsequences:

       A = [1, 3, 5, 7]
       B = [2, 4, 7]
       C = [1, 7]

   Suppose the next element is 8.

       A -> [1, 3, 5, 7, 8]
       B -> [2, 4, 7, 8]
       C -> [1, 7, 8]

   All three subsequences can be extended.

   Suppose the next element is 6.

       None of the three subsequences can be extended.

   In both cases, the only previous element I compared against
   the new element was 7.

   Since I had already established that each subsequence was
   strictly increasing, there was no need to inspect its
   intermediate elements again.

   This led to two observations:

       Validity:
           The last retained element determines whether an
           increasing subsequence can be extended.

       Optimality:
           The length of the subsequence determines how many
           elements have been retained.

   Lesson:
       Separate the information required to determine whether
       a decision is valid from the information required to
       determine whether it is optimal.

       Previously established properties do not need to be
       verified repeatedly.


3. STATE COMPRESSION — WHY CAN SHORTER SUBSEQUENCES BE DISCARDED?

   My concern was that retaining only the longest subsequence
   at the current point might eliminate a shorter subsequence
   that would eventually produce the globally optimal solution.

   This concern is valid under certain circumstances.

   Case 1 — Different ending elements

       A = [1, 3, 5, 9]
       B = [1, 2, 3]

       Remaining elements = [4, 5, 6, 7]

   Although A is currently longer, it cannot be extended by
   any of the remaining elements.

   B, however, can be extended into:

       B = [1, 2, 3, 4, 5, 6, 7]

   Therefore, retaining only the globally longest increasing
   subsequence encountered so far is insufficient.

   Case 2 — Identical ending index

       A = [1, 3, 5, 9]
       B = [2, 9]

   Assume both subsequences end at the same index in the
   original array.

   Any future element x satisfying:

       x > 9

   can extend both A and B.

   Similarly, any future increasing sequence that can extend
   B can also extend A.

   Suppose a future sequence S contains k additional elements.

       len(A + S) = 4 + k
       len(B + S) = 2 + k

   Since:

       4 + k > 2 + k

   B can never compensate for its current disadvantage.

   This establishes that A dominates B.

   Therefore, I only need to retain the longest increasing
   subsequence ending at EACH particular index.

   Furthermore, since the ending element is already available
   through nums[i], I only need to store the subsequence length.

   Lesson:
       A shorter partial solution can be discarded if:

           a. Every future continuation available to it is also
              available to a better partial solution.

           b. The better partial solution remains at least as
              good under every such continuation.

       This is the dominance principle underlying the DP state.


4. FORMULATING THE LONGEST INCREASING SUBSEQUENCE (LIS)

   Consider:

       nums = [1, 3, 2, 4, 1]

   When processing 4, my initial idea was to consider all
   previously constructed increasing subsequences:

       []
       [1]
       [3]
       [2]
       [1, 3]
       [1, 2]

   However, based on the dominance principle:

       Ending index    Subsequences       Preferred
            0          [1]                [1]
            1          [3], [1, 3]        [1, 3]
            2          [2], [1, 2]        [1, 2]

   I only need the length of the preferred subsequence ending
   at each index.

   State:

       dp[i] = length of the longest strictly increasing
               subsequence ending at index i

   The phrase "ending at index i" is essential.

   The longest increasing subsequence within nums[0:i+1] may
   end at some earlier index and consequently have different
   extension possibilities.

   Base case:

       dp[i] = 1

   Every individual element is itself a strictly increasing
   subsequence of length 1.

   Transition:

       dp[i] = max(dp[i], dp[j] + 1)

       where 0 <= j < i and nums[j] < nums[i]

   Interpretation:

       j < i
           Preserves the original ordering of elements.

       nums[j] < nums[i]
           Ensures that appending nums[i] preserves strict
           monotonicity.

       dp[j] + 1
           Extends the optimal increasing subsequence ending
           at j by including nums[i].

       max(dp[i], dp[j] + 1)
           Selects the longest valid extension.

   Worked example:

       nums = [1, 3, 2, 4, 1]

       i    nums[i]    Best subsequence    dp[i]
       0       1       [1]                   1
       1       3       [1, 3]                2
       2       2       [1, 2]                2
       3       4       [1, 3, 4]             3
       4       1       [1]                   1

       dp = [1, 2, 2, 3, 1]

   Correctness:

       Every increasing subsequence ending at i either consists
       solely of nums[i] or has a penultimate element nums[j]
       satisfying j < i and nums[j] < nums[i].

       Since every such j is considered, and dp[j] already
       represents its optimal solution, the recurrence considers
       every possible optimal predecessor.

   Complexity:

       Time:  O(n^2)
       Space: O(n)

   Lesson:
       Define the meaning and data type of a DP state precisely
       before constructing the recurrence.

       If the recurrence performs arithmetic on dp[i], ensure
       that dp[i] represents a numerical quantity rather than
       an entire collection of candidate solutions.


5. DECOMPOSE THE MOUNTAIN BY FIXING THE PEAK

   Having derived the LIS, I needed to incorporate the strictly
   decreasing requirement.

   Instead of simultaneously determining the optimal increasing
   subsequence, decreasing subsequence and peak, consider fixing
   the peak beforehand.

   Suppose:

       nums = [1, 3, 2, 5, 7, 6, 4, 5, 2]

   Fix index 4, whose value is 7, as the peak.

   Possible increasing subsequences ending at the peak:

       A = [1, 3, 5, 7]
       B = [1, 2, 7]

   Possible decreasing subsequences starting at the peak:

       C = [7, 6, 4, 2]
       D = [7, 6, 5, 2]

   My initial assumption was that choosing a particular left
   subsequence would constrain my choice of right subsequence.

   However, consider every combination:

       A + C = [1, 3, 5, 7, 6, 4, 2]
       A + D = [1, 3, 5, 7, 6, 5, 2]
       B + C = [1, 2, 7, 6, 4, 2]
       B + D = [1, 2, 7, 6, 5, 2]

   All four combinations constitute valid mountains.

   There is no requirement concerning the relative values of
   non-peak elements on opposite sides of the mountain.

   The only shared constraint is the peak index.

   Consequently, once the peak is fixed, the two sides can
   be optimised independently.

   Define:

       inc[i] = length of the longest strictly increasing
                subsequence ending at i

       dec[i] = length of the longest strictly decreasing
                subsequence starting at i

   Lesson:
       When multiple optimisation decisions appear dependent,
       identify the variable responsible for their dependency.

       Fixing that variable may decompose the original problem
       into independently solvable subproblems.


6. REVERSE THE PERSPECTIVE — COMPUTE THE DECREASING SUBSEQUENCE

   The increasing subsequence can be computed from left to right.

   Its recurrence is:

       inc[i] = max(inc[i], inc[j] + 1)

       where j < i and nums[j] < nums[i]

   For the decreasing subsequence starting at i:

       dec[i] = max(dec[i], dec[j] + 1)

       where j > i and nums[j] < nums[i]

   Observe that the comparison between element values remains
   identical. Only the direction of the index relationship
   changes.

   Consider:

       Original: [7, 6, 4, 2]
       Reversed: [2, 4, 6, 7]

   A strictly decreasing subsequence becomes a strictly
   increasing subsequence when traversed in reverse.

   Therefore, I can reuse the existing LIS implementation:

       increasing = self.lis(nums)
       decreasing = self.lis(nums[::-1])[::-1]

   The first reversal changes the traversal direction.

   The second reversal restores the correspondence between
   the computed lengths and the original array indices.

   Worked example:

       nums          = [1, 3, 2, 4, 1]
       reversed nums = [1, 4, 2, 3, 1]

       LIS(reversed nums) = [1, 2, 2, 3, 1]

       increasing = [1, 2, 2, 3, 1]
       decreasing = [1, 3, 2, 2, 1]

   Lesson:
       Before deriving a separate algorithm for a symmetric
       subproblem, determine whether reversing the input or
       traversal direction allows an existing algorithm to
       be reused.


7. COMBINE THE TWO OPTIMAL SUBSEQUENCES

   My initial formula was:

       mountain(i) = inc[i] + dec[i] + 1

   The intuition was to combine the longest increasing and
   decreasing subsequences and include the peak.

   However, consider:

       nums = [1, 2, 3, 2, 1]

       inc[2] = 3    # [1, 2, 3]
       dec[2] = 3    # [3, 2, 1]

   Both subsequences already include the peak.

   My proposed formula produces:

       3 + 3 + 1 = 7

   The peak has been counted three times.

   I initially attempted to correct this using:

       mountain(i) = inc[i] + dec[i] - 2

   However, I had inadvertently subtracted three from my
   original expression.

   The correct derivation is:

       mountain(i)
           = elements before peak
           + peak
           + elements after peak

           = (inc[i] - 1) + 1 + (dec[i] - 1)

           = inc[i] + dec[i] - 1

   Alternatively, the two subsequences intersect at exactly
   one element, which must be subtracted once.

   Lesson:
       When combining independently computed quantities,
       explicitly identify what each quantity includes and
       whether their contributions overlap.

       Derive the expression from distinct contributions
       instead of adjusting constants through trial and error.


8. DISTINGUISH VALIDITY FROM OPTIMALITY

   My initial implementation computed:

       maxima = 0

       for i in range(len(nums)):
           maxima = max(maxima, increasing[i] + decreasing[i] - 1)

   Although the length calculation was correct, I had omitted
   the requirement that both sides of the mountain must exist.

   Consider:

       nums = [1, 2, 3, 4, 5, 1, 6, 7, 8]

       inc  = [1, 2, 3, 4, 5, 1, 6, 7, 8]
       dec  = [1, 2, 2, 2, 2, 1, 1, 1, 1]

       i    nums[i]    inc[i]    dec[i]    Length    Valid
       0       1          1         1         1        No
       1       2          2         2         3        Yes
       2       3          3         2         4        Yes
       3       4          4         2         5        Yes
       4       5          5         2         6        Yes
       5       1          1         1         1        No
       6       6          6         1         6        No
       7       7          7         1         7        No
       8       8          8         1         8        No

   My implementation would select index 8, producing the
   strictly increasing subsequence:

       [1, 2, 3, 4, 5, 6, 7, 8]

   Despite being longer, this is not a mountain.

   The smallest permissible mountain is:

       [1, 2, 1]

   At its peak:

       inc[i] = 2
       dec[i] = 2

   Therefore, the necessary and sufficient condition for
   index i to serve as a valid peak is:

       inc[i] > 1 and dec[i] > 1

   The correct implementation must enforce this condition
   before updating the maximum.

   Lesson:
       Every optimisation problem contains two separate concerns:

           Feasibility:
               What constitutes a valid candidate?

           Objective:
               Which valid candidate is optimal?

       An objective function alone does not necessarily enforce
       the constraints of the original problem.


9. GLOBAL OPTIMALITY AND FINAL FORMULATION

   The original objective was to minimise the number of removals.

   Since every element is either retained or removed:

       removals + retained = n

       removals = n - retained

   Since n is constant:

       minimise(removals) = n - maximise(retained)

   Therefore, the problem is equivalent to finding the longest
   valid mountain subsequence.

   Let:

       P = {i | inc[i] > 1 and dec[i] > 1}

   Then:

       maximum_mountain_length =
           max(inc[i] + dec[i] - 1 for i in P)

       minimum_removals =
           n - maximum_mountain_length

   Proof of global optimality:

       Consider any optimal mountain subsequence with peak p.

       Its increasing portion cannot be longer than inc[p],
       by the definition of the LIS ending at p.

       Its decreasing portion cannot be longer than dec[p],
       by the definition of the LDS starting at p.

       Therefore:

           optimal_length <= inc[p] + dec[p] - 1

       Since the two optimal subsequences can be combined
       independently at p, this upper bound is achievable.

       Hence:

           optimal_length_at_p = inc[p] + dec[p] - 1

       Since every valid peak is considered, the maximum over
       all valid peaks must be globally optimal.


SUMMARY OF COMPLEXITY IMPROVEMENTS

   Brute-force enumeration:

       Candidate subsequences: 2^n
       Validation per candidate: O(n)

       Time:  O(n * 2^n)
       Space: O(n) auxiliary space with depth-first enumeration

   Dynamic programming:

       Increasing subsequences: O(n^2)
       Decreasing subsequences: O(n^2)
       Peak enumeration:        O(n)

       Time:  O(n^2)
       Space: O(n)

   The exponential improvement arises from discarding dominated
   histories and retaining only the optimal subsequence length
   for each ending or starting index.
"""

"""
GENERAL TECHNIQUES AND PATTERNS TO REMEMBER


1. DISTINGUISH SUBARRAYS FROM SUBSEQUENCES

   Subarray:
       Elements must remain contiguous.

   Subsequence:
       Elements may be removed from arbitrary positions while
       preserving the relative order of retained elements.

   Boundary-based formulations may unintentionally exclude valid
   subsequences containing intermediate removals.


2. REVERSE THE OPTIMISATION OBJECTIVE

   When the total quantity is fixed:

       removed + retained = total

   Minimising removals is equivalent to maximising retention.

   Consider whether the complementary objective exposes a
   simpler mathematical structure.


3. IDENTIFY THE MINIMUM SUFFICIENT STATE

   Ask:

       - What information about previous decisions affects
         the validity of future decisions?

       - What information determines the quality of the
         current solution?

       - Which historical details can safely be forgotten?

   Store only the information necessary to answer these questions.


4. DISTINGUISH VALIDITY FROM OPTIMALITY

   Validity determines which transitions are permissible.

   Optimality determines which permissible transitions should
   be preferred.

   Both must be represented in the formulation.


5. IDENTIFY DOMINATED STATES

   Given two partial solutions A and B, determine whether:

       a. Every valid continuation of B is also available to A.

       b. A produces an equal or better result under every
          such continuation.

   If both hold, B can safely be discarded.

   This provides a mathematical justification for state
   compression.


6. DISTINGUISH GLOBAL FROM CONDITIONAL OPTIMALITY

   The globally best partial solution may prevent future
   improvements available to an inferior partial solution.

   Instead, determine the best partial solution subject to
   a particular condition.

   Examples:

       Longest subsequence ending at i.
       Cheapest path ending at vertex v.
       Maximum profit with remaining capacity w.

   The conditioning variable preserves relevant differences
   between future possibilities.


7. DEFINE THE DP STATE BEFORE THE RECURRENCE

   Complete the following sentence precisely:

       dp[i] represents __________________________.

   Then determine:

       - Data type.
       - Base case.
       - Valid predecessors.
       - Transition.
       - Traversal order.
       - Final aggregation.

   Check that the recurrence is consistent with the stated
   meaning of the DP state.


8. FIX A SHARED VARIABLE TO EXPOSE INDEPENDENCE

   When two subproblems appear dependent, identify the variable
   through which they interact.

   Fix that variable and determine whether the remaining
   decisions can be optimised independently.

   If the number of possible values is manageable, enumerate
   them and select the globally optimal result.


9. EXPLOIT SYMMETRY

   When two subproblems have similar mathematical structures,
   compare their recurrences.

   Consider transformations such as:

       - Reversing the input.
       - Reversing the traversal direction.
       - Reversing a comparison.
       - Swapping the roles of two variables.

   A transformation may allow an existing algorithm to be reused.


10. ACCOUNT FOR OVERLAPPING CONTRIBUTIONS

    Before adding two computed quantities, determine whether
    they include any shared elements.

        Combined = left + right - overlap

    Derive the expression explicitly to avoid off-by-one errors.


11. PRECOMPUTE IN BOTH DIRECTIONS

    When evaluating an index requires information from both
    its left and right sides, consider:

        a. A forward pass to compute left-side information.
        b. A backward pass to compute right-side information.
        c. A final pass to combine the results.

    This avoids solving both subproblems independently from
    scratch for every candidate index.


12. TEST THE SMALLEST VALID AND NEARLY VALID EXAMPLES

    For this problem:

        [1, 2, 1]       Smallest valid mountain.
        [1, 2, 3]       Missing decreasing portion.
        [3, 2, 1]       Missing increasing portion.
        [1, 2, 2, 1]    Violates strict monotonicity.
        [1, 3, 2, 4, 1] Requires an intermediate removal.

    Each example isolates a particular assumption.

    Construct examples that challenge individual components
    of the formulation before implementing the complete algorithm.
"""

"""
METACOGNITIVE REVIEW


My strongest reasoning in this problem occurred when I questioned
whether discarding a currently shorter subsequence could sacrifice
global optimality.

This was an important objection because it challenged the
correctness of the proposed state compression.

However, I experienced difficulty independently identifying the
conditions under which two partial solutions could be compared
and one safely discarded.


1. TENDENCY TO PRESERVE EXCESSIVE INFORMATION

   I initially assumed that determining whether a new element
   could be retained required remembering every previously
   retained element.

   I had difficulty distinguishing between information required
   to establish a property and information required to preserve
   an already established property.

   Improvement:

       Assume the partial solution is already valid.

       Then ask:

           What is the smallest amount of information I need
           to verify that the next operation preserves its
           validity?


2. DIFFICULTY IDENTIFYING EQUIVALENT HISTORIES

   I recognised the exponential number of possible paths but
   initially struggled to determine which paths represented
   effectively identical future decisions.

   I approached the problem by examining how previous decisions
   differed, while insufficiently examining whether those
   differences affected future possibilities.

   Improvement:

       Construct two different histories.

       Give them the same remaining input.

       Attempt to find a future continuation that distinguishes
       them.

       If none exists, establish mathematically why their future
       possibilities are equivalent.

       Then determine whether one history dominates the other.


3. HEALTHY SCEPTICISM ABOUT LOCAL OPTIMALITY

   I correctly questioned whether retaining the longest current
   subsequence could eliminate a globally optimal solution.

   This demonstrates an awareness that locally optimal decisions
   do not automatically guarantee global optimality.

   However, I relied on external guidance to distinguish between
   globally longest subsequences and longest subsequences ending
   at a particular index.

   Improvement:

       Whenever I doubt a greedy or DP decision, construct two
       competing partial solutions and ask:

           - What advantage does the inferior solution possess?
           - Which variable gives it that advantage?
           - Can I incorporate that variable into my state?
           - Once that variable is fixed, does the advantage
             disappear?

       A counterexample to a proposed optimisation may reveal
       the missing state variable.


4. PREMATURE FORMULATION OF RECURRENCES

   I proposed a numerical recurrence:

       dp[i] = max(dp[i], dp[j] + 1)

   while describing dp[i] as a collection of previous states
   and proposing an empty list as its initial value.

   This indicated that my mathematical intuition had developed
   faster than my precise definition of the underlying state.

   Improvement:

       Before writing a recurrence, define the state in one
       unambiguous sentence.

       Verify that the base case, data type and transition
       all agree with that definition.


5. DIFFICULTY RECOGNISING CONDITIONAL INDEPENDENCE

   I initially assumed that choosing a particular increasing
   subsequence would constrain the decreasing subsequence,
   even after fixing the peak.

   I accepted the apparent dependency without identifying
   a concrete mechanism through which one choice affected
   the other.

   Improvement:

       When I believe two decisions are dependent, explicitly
       identify which constraint connects them.

       Ask:

           Can changing decision A invalidate decision B?

           If so, under precisely what condition?

           Does fixing some shared variable eliminate that
           dependency?

       Avoid assuming dependency merely because two decisions
       contribute to the same final solution.


6. INSUFFICIENT ARITHMETIC VALIDATION

   I correctly identified that the peak was counted three times
   but incorrectly adjusted the original expression.

   This error could have been detected immediately using the
   smallest valid mountain:

       [1, 2, 1]

   Improvement:

       Whenever deriving a counting formula:

           a. Identify exactly what each term counts.
           b. Express the result using disjoint contributions.
           c. Simplify the expression algebraically.
           d. Test it against the smallest valid example.


7. GAP BETWEEN CONCEPTUAL UNDERSTANDING AND IMPLEMENTATION

   I had already established that both subsequences must have
   a length greater than 1.

   Nevertheless, I omitted this condition when implementing
   the final aggregation.

   I understood the constraint conceptually but failed to
   translate it into an executable condition.

   Improvement:

       Before submitting an implementation, map every derived
       mathematical condition to a corresponding line of code.

       For this problem:

           Strict monotonicity  -> nums[j] < nums[i]
           Relative ordering    -> j < i
           Peak validity        -> inc[i] > 1 and dec[i] > 1
           Shared peak          -> inc[i] + dec[i] - 1
           Minimum removals     -> n - maximum_length

       Every requirement should either be explicitly enforced
       or provably guaranteed by the algorithm.


HOW TO APPROACH FUTURE DP PROBLEMS

   1. Formulate the brute-force decision tree.

   2. Identify what makes a partial solution valid.

   3. Assume the partial solution is already valid and determine
      what information is necessary to extend it.

   4. Construct competing histories and compare their future
      possibilities.

   5. Identify equivalent and dominated histories.

   6. Define the minimum sufficient DP state.

   7. Derive the base case and recurrence.

   8. Identify shared variables whose fixation may expose
      independent subproblems.

   9. Establish correctness using a mathematical argument.

   10. Validate every constraint against the implementation.


KEY TAKEAWAY:

   My primary difficulty was identifying which differences
   between partial solutions are relevant to future decisions.

   I should develop the habit of reasoning backwards from
   future decisions to determine what information must be
   preserved about the past.

   The central question in dynamic programming is:

       What can I safely forget about the past without
       compromising my ability to make optimal decisions
       in the future?
"""

class Solution:
    def lis(self, nums: list[int]) -> list[int]:
        # dp[i] = max(dp[i], dp[j] + 1), where j < i & nums[j] < nums[i]
        dp = []
        for i in nums:
            dp.append(1)

        for i in range(len(nums)):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)

        return dp


    def minimumMountainRemovals(self, nums: list[int]) -> int:
        increasing = self.lis(nums)
        decreasing = list(reversed(self.lis(list(reversed(nums)))))

        maxima = 0
        for i in range(len(nums)):
            if increasing[i] != 1 and decreasing[i] != 1:
                maxima = max(maxima, increasing[i] + decreasing[i] - 1)
        
        return len(nums) - maxima
        
