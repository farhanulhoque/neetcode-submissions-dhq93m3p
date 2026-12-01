class MinStack:

    def __init__(self):
        # One stack for holding (value, min_so_far) tuples
        self.stack = []

    def push(self, val: int) -> None:
        # Compute the running min: smaller of val and the previous entry's stored min (or val if empty). We compare against self.stack[-1][1] — the previous entry's min, not its value.
        curMin = min(val, self.stack[-1][1] if self.stack else val)
        # Push the pair (val, curMin) as a single unit
        self.stack.append((val, curMin))

    def pop(self) -> None:
        # This removes the whole tuple at once
        self.stack.pop()

    def top(self) -> int:
        # return the first field [0] (the actual value)
        return self.stack[-1][0]

    def getMin(self) -> int:
        # return the second field [1] (the min at this level)
        return self.stack[-1][1]
    

    # TC: push -> O(1), One append to each stack, one min comparison; pop -> O(1), One pop; top -> O(1), Read [0] of the top tuple; getMin -> O(1), Read [1] of the top tuple
    # SC: O(n) -> Each element stores a pair — still linear, just doubled per entry

    # Solution Description: Instead of two parallel stacks, we use one stack where each entry is a pair: (value, min_so_far). The value is the actual element; min_so_far is the minimum of everything in the stack up to and including this element. Since each entry carries its own min, getMin just reads the top entry's second field — instant. Push and pop operate on single tuples, so the value and its associated min can never fall out of sync.
    

    
    # ----- Deep Dive -----

    # Why store the min ALONGSIDE each element (the core design) ->

            # The challenge: getMin() must be O(1), but the minimum CHANGES as you push and pop. A
            # naive getMin() would scan the whole stack for the smallest → O(n). Too slow.

            # The trick: alongside each value, store the MINIMUM of the entire stack AT THE MOMENT
            # that value was pushed (i.e. the min of that value and everything below it).

            #     each entry = (value, min-so-far). The min-so-far at the TOP of the stack is always
            #     the current minimum of the whole stack → getMin() just reads stack[-1][1] → O(1).

            #     why does the top's min-so-far = the whole stack's min? because each entry's
            #     min-so-far is the min of ITSELF and everything beneath it. The top entry sits above
            #     everything, so its min-so-far accounts for ALL current elements → it's the global
            #     min.

            #     stack of values [5, 3, 7] pushed in that order:
            #     entry for 5: min-so-far = 5.
            #     entry for 3: min-so-far = min(3, 5) = 3.
            #     entry for 7: min-so-far = min(7, 3) = 3.
            #     → stack = [(5,5), (3,3), (7,3)]. Top's min-so-far = 3 = the current min. ✓

            # By precomputing and storing the min at push time, getMin becomes a simple lookup. We
            # trade a little extra memory (one min per entry) for O(1) min retrieval.



    # Why min(val, stack[-1][1]) on push (maintaining the running min) ->

            # When pushing a new value, its min-so-far is the smaller of:
            #     - the new value itself (val), and
            #     - the min-so-far of the CURRENT top (stack[-1][1]) — i.e. the min of everything
            #     already in the stack.

            #     minVal = min(val, stack[-1][1]) → the min of the new value and all below it.

            # This CHAINS the running minimum: each entry's min builds on the previous entry's min.
            # We never rescan — we just compare the new value to the already-computed min below it.

            #     push 5 (empty): minVal = 5 → (5,5).
            #     push 3: minVal = min(3, 5) = 3 → (3,3).
            #     push 7: minVal = min(7, 3) = 3 → (7,3).  (7 didn't lower the min, so min stays 3)

            # The "if self.stack else val": if the stack is EMPTY, there's no previous min to compare
            # to, so the new value is trivially its own min. This handles the first push.

            #     this O(1) min-update per push is what keeps push O(1) while maintaining the min —
            #     no scanning, just one comparison to the top's stored min.
    


    # Why all four operations are O(1) (the design win) ->

            # The design achieves O(1) for ALL operations, which is the problem's core requirement:

            #     push: one min comparison + one append → O(1).
            #     pop: one removal → O(1).
            #     top: read the top's value → O(1).
            #     getMin: read the top's stored min → O(1).  ← the hard one, made O(1) by the design.

            # The naive approaches fail the O(1) getMin bar:
            #     - scan for min on getMin() → O(n) getMin. ✗
            #     - track a single min variable → O(n) pop (rescan when the min is removed). ✗

            # Storing (value, min-so-far) per entry is what makes getMin O(1) WITHOUT making pop
            # O(n). It's the classic space-time tradeoff: a little extra memory (one min per element,
            # O(n) total space) buys O(1) time on every operation.

            #     this "augment each element with precomputed auxiliary info so a query is O(1)" is a
            #     common design technique — store what you'd otherwise have to compute on demand.
    





