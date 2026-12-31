class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # ---- Phase 1: find the meeting point inside the cycle ----
        # Both slow and fast pointers start at index 0
        slow, fast = 0, 0
        # Loop until they meet inside the cycle
        while True:
            # slow follows one pointer (Moves one step). This is the array version of slow = slow.next
            slow = nums[slow]
            # fast follows two pointers (Moves two steps)
            fast = nums[nums[fast]]

            # When they meet somewhere inside the cycle, break out of the loop
            if slow == fast:
                break
        
        # ---- Phase 2: find the cycle entrance ----
        # A new pointer starts back at index 0
        slow2 = 0
        # Loop until the two pointers meet (both move one step)
        while True:
            # slow continues from the meeting point, one step at a time
            slow = nums[slow]
            # slow2 moves from the start, one step at a time
            slow2 = nums[slow2]

            # Where they meet is the cycle entrance (the duplicate). The returned slow is the duplicate value. It just so happens that this value also equals the cycle entrance index
            if slow == slow2:
                return slow
        
        
        # TC: O(n) -> Phase 1 meets within O(n) steps (fast closes the cycle gap); phase 2 reaches the entrance in O(n). Total linear.
        # SC: O(1) -> Only a few integer pointers — no hash set, no array modification. This is the whole point.
        
        # Solution Description: The trick: treat each array element as a pointer. From index i, "follow the pointer" to index nums[i]. Because values are in [1, n] and there are n+1 of them, following these pointers always stays in bounds — and the one duplicate value guarantees that two different indices point to the same place, creating a cycle. Finding the duplicate becomes finding the entrance to that cycle — exactly what Floyd's Tortoise and Hare solves. Phase 1: fast/slow pointers until they meet inside the cycle. Phase 2: reset one pointer to the start; move both one step at a time; where they meet is the cycle's entrance, which is the duplicate number.



        # ----- Deep Dive -----

        # Why an array can be treated as a linked list (slow = nums[slow]) ->

                # Treat each INDEX as a node, and the VALUE stored there as its next pointer:

                #     index i → index nums[i]

                #     index:  0  1  2  3  4
                #     value:  1  3  4  2  2

                #     0 → 1 → 3 → 2 → 4
                #                 ↑   |
                #                 └───┘

                # Why is this always safe? There are n + 1 elements, so the valid indices are
                # 0..n. Every value is in 1..n, so every value is also a valid index. You can
                # follow these pointers forever without going out of bounds.
        


        # Why the duplicate is the cycle's entrance -> 

                # A duplicate means two different indices hold the same value:

                #     nums[3] = 2  and  nums[4] = 2

                # In linked-list terms, two nodes point to the SAME node:

                #     index 3 → index 2
                #     index 4 → index 2

                # Now look at a cycle's entrance. It's the one node on the path that is
                # reached from two places:
                #     - from the tail leading into the cycle    (3 → 2)
                #     - from the last node inside the cycle     (4 → 2)

                # Two arrows into node 2 means two indices store the value 2.
                # So the entrance's index IS the duplicated value.

                # Why must there be a cycle at all? There are finitely many nodes, and every
                # node has a next pointer (there's no None). If you keep walking, you must
                # eventually revisit a node.

                # The cycle's entrance has two arrows pointing into it, so two indices hold that value. That makes it the 
                # duplicate. Finding the duplicate and finding the entrance are the same problem.
        


        # Why you start at index 0 ->

                # Values are in 1..n, so NO element has the value 0. Nothing points to
                # index 0, so index 0 can never be inside a cycle.

                # This guarantees you start on the tail, outside the cycle, and then walk
                # into it through its entrance.

                # Nothing points to index 0, so it's always outside every cycle. Starting there guarantees that you enter 
                # the cycle through the duplicate.


                # Starting elsewhere can give a wrong answer:

                #     nums = [3, 1, 3, 2]     (the duplicate is 3)

                #     index 1 → index 1       a self-loop, but 1 is NOT duplicated
                #     0 → 3 → 2 → 3           the cycle reached from 0, entrance = 3 

                # If you started at index 1, you'd be stuck in that loop and return 1. 
        


        # Why slow and fast must meet (Phase 1) -> 

                # Once both pointers are inside the cycle, fast gains exactly 1 step on slow
                # per iteration. The gap between them shrinks like this:

                #     3 → 2 → 1 → 0   they meet

                # Because the gap shrinks by exactly 1, fast can't jump over slow.


                # Reading nums[nums[fast]] from the inside out:
                #     nums[fast]         → first step
                #     nums[ that index ] → second step

                # It's the array version of fast.next.next.

                # Linked List Cycle needed `while fast and fast.next` in case the list ended.
                # Here the list never ends, so no None check is needed.
        


        # Why the meeting point isn't the answer ->

                # Phase 1 only proves that the pointers met SOMEWHERE in the cycle.
                # On our example:

                #     start:   slow = 0   fast = 0
                #     step 1:  slow = 1   fast = 3
                #     step 2:  slow = 3   fast = 4
                #     step 3:  slow = 2   fast = 4
                #     step 4:  slow = 4   fast = 4   ← meet at index 4

                # But the duplicate is 2, not 4.
        


        # Why Phase 2 lands on the entrance ->

                # Let:
                #     p = steps from index 0 to the entrance
                #     x = steps from the entrance to the meeting point
                #     C = length of the cycle

                # When they meet, slow has walked d steps and fast has walked 2d.
                # They're on the same node, so the extra d steps fast took must be whole laps:

                #     d = a multiple of C

                # Slow's own path was p steps to the entrance, then x more, plus maybe some
                # full laps. So:

                #     p + x = a multiple of C

                # Rearranged:

                #     p = (some full laps) - x


                # What that means for two pointers moving one step at a time:

                #     slow2 starts at index 0. After p steps it's at the entrance.

                #     slow starts x steps PAST the entrance. After p more steps it's
                #     p + x steps past the entrance, which is a whole number of laps,
                #     so it's ALSO at the entrance.

                # They arrive at the same time. They can't meet any earlier, because until
                # then slow2 is still on the tail and slow is inside the cycle.


                # Check with our example:  p = 3 (0→1→3→2),  x = 1 (2→4),  C = 2
                #     p + x = 4 = 2 full laps ✓

                #     start:   slow = 4   slow2 = 0
                #     step 1:  slow = 2   slow2 = 1
                #     step 2:  slow = 4   slow2 = 3
                #     step 3:  slow = 2   slow2 = 2   ← meet at the entrance
                #     return 2 
        


        # Why you return slow, not nums[slow] ->

                # slow holds an INDEX, and the entrance's index is the duplicated VALUE.
                # (Tricky Part 2: two indices store the value 2, so both point to index 2.)

                #     slow = 2         → the answer
                #     nums[slow] = 4   → where the entrance points next 






