class Solution:
    def isValid(self, s: str) -> bool:

        # This Stack is to hold unmatched opening brackets
        stack = []
        # Map each closing bracket to its matching opening bracket
        closeToOpen = {")": "(", "}": "{", "]": "["}

        # Scan each character in s
        for char in s:
            # Check if the current char is a closing bracket (keys of the map are closers)
            if char in closeToOpen:
                # If the Stack is non-empty AND its top is the matching opener, Match found — pop the opener off
                if stack and stack[-1] == closeToOpen[char]:
                    stack.pop()
                # No match (wrong type or empty stack) → invalid
                else:
                    return False
            # It's an opening bracket → push it into the stack
            else:
                stack.append(char)
        
        # Valid only if the stack is empty — every opener got matched. An opener-without-closer fails.
        return True if not stack else False

        # TC: O(n) -> Single pass through the string; each push/pop is O(1)
        # SC: O(n) -> Worst case all openers (e.g. "(((((") → stack holds up to n characters

        # Solution Description: Brackets must close in last-in-first-out order — the most recently opened bracket is the one that must close next. That's exactly what a stack models. Push every opening bracket onto the stack. When a closing bracket appears, check whether the top of the stack is its matching opener: if yes, pop it; if no (or the stack is empty), the string is invalid. At the end, a truly valid string leaves the stack empty — every opener was matched. A leftover opener means something never closed.

        

        # ----- Deep Dive -----

        # Why a stack, when Generate Parentheses only needed counts ->

                # With one bracket type, counts are enough. With three types, ORDER matters:

                #     "([)]"  has one of each bracket, and no prefix closes too many.
                #             Counting says valid, but it's INVALID: when ")" arrives,
                #             the most recent open bracket is "[", not "(".

                # Counts tell you HOW MANY are open. The stack also tells you WHICH ONE
                # must close next.

                # The stack holds every bracket still waiting to be closed, and the top is the only one allowed to close next.
        


        # Why the map goes from close to open ->

                # You only need a lookup when you see a CLOSING bracket, to ask:
                # "which opening bracket should be on top?"

                #     c = "]" → closeToOpen["]"] = "[" → is "[" on top?

                # Its keys are exactly the closing brackets, so `c in closeToOpen`
                # also answers "is this a closing bracket?"

                # One map does two jobs: it identifies closing brackets and tells you what each one must match.
        


        # Why check "stack and" first ->

                # For s = "]", the stack is empty when "]" arrives:
                #     stack[-1] on an empty list → IndexError

                # `and` short-circuits: if stack is empty (falsy), Python never evaluates
                # stack[-1]. The code goes to the else and returns False, which is right,
                # because there's nothing for "]" to close.

                # The order matters. stack[-1] == ... and stack would still crash.

        

        # Why you can return False immediately ->

                # You reach this else in two cases:
                #     1. Empty stack: a closing bracket with nothing open     "]"
                #     2. Wrong top:   the most recent open bracket is another type   "(]"

                # Neither can be fixed by later characters. In "(]", the "]" has already
                # arrived in the wrong place, whatever comes next.

                # A bad close is permanent, so there's no reason to keep scanning.
        


        # Why the last line is return not stack, not return True ->

                # For s = "((", the loop never hits a bad close, so it finishes normally.
                # But the stack is ["(", "("], with two brackets never closed → INVALID.

                #     empty stack     → everything was closed → True
                #     non-empty stack → something is left open → False









        