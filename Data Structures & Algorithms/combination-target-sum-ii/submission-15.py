class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # Sort so duplicate values sit next to each other (essential for the skip rule)
        candidates.sort()
        # Result list
        result = []
        # the running combination
        combo = []

        # Helper: start = the first index this call may pick from; total = the sum of everything currently in combo
        def backtrack(start, total):
            # Success: sum equals target → record a copy
            if total == target:
                result.append(combo.copy())
                return

            # Try each candidate from start onward
            for i in range(start, len(candidates)):
                # If this value equals the previous one and we're not at the first pick of this level (i > start), skip it
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                # Check for overshoot after recursing. Everything after this is at least as big.
                if total + candidates[i] > target:
                    break

                # Choose candidates[i]
                combo.append(candidates[i])
                # Recurse with i+1 (each element used at most once) and the updated sum
                backtrack(i + 1, total + candidates[i])
                # Un-choose (backtrack)
                combo.pop()

        # Start: index 0, sum 0 
        backtrack(0, 0)
        # Return all unique combinations
        return result


        # TC: O(n · 2ⁿ) -> In the worst case, each element is include-or-exclude → up to 2ⁿ combos explored (like Subsets). The skip rule and pruning CUT this substantially in practice. Each recorded combination costs O(n) to copy. Sorting is O(n log n) — dominated by the exponential search.
        # SC: O(n) -> recursion depth ≤ n (each level advances the index) → O(n) stack. the `combo` list holds at most n elements → O(n). So total is O(n). 


        # Solution Dexcription: This is Combination Sum, but with two changes: no reuse (each element at most once → recurse with i+1), and the input has duplicates. The duplicate input is the real problem. If candidates = [1,1,2] and we naively backtrack, we'd generate [1,2] twice — once using the first 1, once using the second — even though they're identical combinations. To prevent this, we sort the array (so duplicates are adjacent), then apply a skip rule: within a single recursion level, if the current element equals the previous one, skip it. This ensures each distinct value is only started once per level, eliminating duplicate combinations while still allowing genuine repeats that come from separate positions in the array. We stop a branch on success (sum == target) or prune (sum > target).


        # ----- Deep Dive -----

        # Why sort first (making duplicates adjacent) -> 

                # We sort the candidates up front. This does TWO things, both essential:

                # 1. DUPLICATES BECOME ADJACENT: after sorting, equal values sit next to each other
                # ([1,1,2,...]). This lets us detect a duplicate by simply comparing to the PREVIOUS
                # element (candidates[i] == candidates[i-1]) — the skip logic in Tricky Part 2 relies
                # on this adjacency.

                # 2. ENABLES EARLY TERMINATION: sorted ascending means once a candidate exceeds the
                # remaining target, ALL later candidates do too (they're even bigger) → we can break
                # (Tricky Part 4). Without sorting, we couldn't break early.

                #     [10,1,2,7,6,1,5] unsorted: the two 1's aren't adjacent → can't detect dupes by
                #     neighbor comparison. And a big number early wouldn't let us prune.
                #     [1,1,2,5,6,7,10] sorted: 1's adjacent (dupe detection works), ascending (pruning
                #     works). 

                # Sorting is O(n log n) up front, cheap relative to the backtracking, and it's the
                # enabler for BOTH the dedup and the pruning. This is the standard first step for
                # "combinations with duplicate inputs" problems.
        


        # The dedup line — if i > start and candidates[i] == candidates[i-1]: continue ->

                # With duplicate inputs, we'd generate duplicate COMBINATIONS unless we skip carefully.
                # The rule: at any given recursion level (a single for-loop), don't start a branch with
                # the same value twice. The condition has TWO parts, both crucial:

                #     candidates[i] == candidates[i-1]: this candidate is a duplicate of the previous one.
                #     i > start: ...AND we're NOT at the first position of this level's loop.

                # Why BOTH parts? The subtle, famous distinction:

                #     i == start (the FIRST pick at this level): this is the FIRST time we use this value
                #     at this level — ALLOWED. Even if it equals the previous, we need it (e.g. picking
                #     the first 1 in [1,1,6]).

                #     i > start (a LATER pick at this level): choosing a duplicate value here would start
                #     a branch IDENTICAL to the one the first occurrence already started → SKIP it (avoids
                #     duplicate combinations).

                #     the key insight: duplicates are fine ACROSS levels (deeper in recursion — using both
                #     1's in [1,1,6]), but NOT at the SAME level (two sibling branches both starting with
                #     1 → identical subtrees → duplicate combos).

                #     [1,1,2,5,...], target 8, at the top level (start=0):
                #     i=0 (first 1): use it → explore [1, ...] → can still pick the second 1 deeper → [1,1,6].
                #     i=1 (second 1): i > start (1 > 0) and candidates[1]==candidates[0] → SKIP. (starting
                #         a NEW top-level branch with 1 would just re-generate everything the first 1 did.)
                #     → so [1,1,6] IS found (both 1's used, across levels), but we DON'T generate a second
                #     [1,...] branch at the top (which would duplicate).

                # This "i > start && equal → skip" is THE canonical dedup for combinations with duplicate
                # inputs. The i > start (not i > 0) is what distinguishes "same level" from "across levels."
        


        # Why backtrack(i + 1, ...) — each number used once ->

                # Each number may be used AT MOST ONCE (unlike Combination Sum I, where reuse was
                # allowed). We enforce this by recursing with start = i + 1:

                #     i + 1 means "the next choice must come from a position AFTER i" → we can never pick
                #     index i again → each ELEMENT is used at most once.

                #     contrast Combination Sum I (reuse allowed): it recursed with start = i (same index),
                #     letting you pick candidates[i] again. Here, i + 1 forbids that.

                #     note: "each element once" refers to each ARRAY POSITION, not each value. Duplicate
                #     VALUES at different positions (the two 1's) CAN both be used — because they're
                #     different indices, and recursing i+1 from the first 1 (index 0) still allows picking
                #     the second 1 (index 1). That's how [1,1,6] is valid.

                #     picking index 0 (first 1) → recurse start=1 → can pick index 1 (second 1) → [1,1] →
                #     continue to 6 → [1,1,6]. Both 1's used (different positions), each position once. ✓

                # So i+1 enforces "each position used once," while the sorted-adjacency + dedup line
                # (Part 2) prevents duplicate COMBINATIONS. Together: use each element once AND no dup
                # combos.
        


        # Why you copy, then return -> 

                # WHY COPY: result.append(combo) would store a reference to the shared list.
                #     Later pops would empty it, and you'd end with [[], [], [], []].

                # WHY RETURN: every candidate is positive, so adding anything more would
                #     overshoot. This combination can't be extended.
        


        # Why continue for duplicates but break for overshoot ->

                # Duplicate: only THIS candidate is a problem. Later ones may be fine
                #         → continue (skip one).

                # Overshoot: this candidate AND all later ones are too big
                #         → break (end the level).

                # If you used break for duplicates, the top level would stop at the second 1
                # and never start from 2, so you'd lose [2,6].
        


        # i > start and i + 1 do different jobs ->

                # i + 1      → the next pick comes from a later index, so each POSITION
                #             is used at most once.
                # i > start  → the same VALUE can't fill the same slot twice, so no
                #             combination is repeated.


                                        







