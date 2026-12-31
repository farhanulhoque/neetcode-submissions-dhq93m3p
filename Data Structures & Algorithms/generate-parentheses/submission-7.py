class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        # This is to collect all valid parentheses strings
        result = []
        # This is the string being built (a list of chars, joined at the end)
        combo = []

        # Helper: openN = opens used so far, closeN = closes used so far
        def backtrack(openN, closeN):
            # Success: used all n opens and all n closes → string is complete and valid → record it
            if openN == closeN == n:
                result.append("".join(combo))
                return
            
            # Rule 1: can we add "("? Only if we haven't used all n opens
            if openN < n:
                # Add "(", recurse (one more open), then undo
                combo.append("(")
                backtrack(openN + 1, closeN)
                combo.pop()
            
            # Rule 2: can we add ")"? Only if there's an unmatched open (more open ones)
            if closeN < openN:
                # Add ")", recurse (one more close), then undo
                combo.append(")")
                backtrack(openN, closeN + 1)
                combo.pop()
        
        # Start with 0 opens, 0 closes
        backtrack(0, 0)
        # Return all valid strings
        return result

        
        # TC: O(4ⁿ / √n) -> The number of valid parentheses strings is the nth Catalan number, C(n) ≈ 4ⁿ / (n^1.5 · √π). For each valid string we do "".join(stack), costing O(n). So total ≈ O(n · 4ⁿ / n^1.5) = O(4ⁿ / √n). The pruning is what keeps us near the Catalan count rather than 2^(2n): we only build valid strings, not all possible ( / ) strings.
        # SC: O(n) ->  recursion depth = 2n (one frame per character placed) → O(n). The `combo` list holds at most 2n characters → O(n). O(n) extra space, not counting stored results.
        
        # What's a Catalan Number? -> A Catalan number is the nth term of the sequence 1, 1, 2, 5, 14, 42, .... It counts the valid parentheses strings for n pairs exactly: n=2 gives C(2)=2 strings, n=3 gives C(3)=5, and so on. So when we say "there are Catalan-many valid strings," we mean this specific, well-studied count. The nth Catalan number is C(n) = (2n)! / ((n+1)! · n!), which grows roughly like 4ⁿ / n^1.5. The Catalan numbers count a whole family of "nesting/balancing" structures — valid parentheses, the number of distinct binary search trees with n nodes (relevant to your Trees work), polygon triangulations, and more. Whenever you count balanced or non-crossing arrangements, Catalan numbers tend to appear.


        # Solution Description: Unlike the previous problems (which picked elements from an array), here each step chooses one of two characters: ( or ). The art is knowing when each is allowed, so we only ever build valid strings. Two rules govern the choices, tracked by counts of open and close parentheses used so far: 1. We can add ( as long as we haven't used all n opens (open < n). 2. We can add ) only if it would have a matching open before it (close < open). We build the string character by character, applying these rules to decide which additions are legal. When the string reaches length 2n (all n pairs placed), it's a complete valid string. The constraints prune invalid paths before we explore them — so we never generate a malformed string in the first place.


        # ----- Deep Dive -----

        # Why two counters are enough (def backtrack(openN, closeN)) -> 

                # openN  = how many "(" are placed so far
                # closeN = how many ")" are placed so far

                # With only one bracket type, validity depends only on counts:
                #     1. No prefix ever has more ")" than "("
                #     2. The final string has n of each

                # You don't need a stack, as you did in Valid Parentheses (#20). There, the
                # stack was needed to match different TYPES: (), [], {}.
        


        # Why the close rule is closeN < openN, not closeN < n ->

                # "(" has a budget: you can place n of them, any time you have some left.
                # ")" needs a partner: it must close a "(" that is already open.

                # With closeN < n instead, the very first character could be ")":
                #     n = 1 would give ["()", ")("]   ← ")(" is invalid

                # You don't need a separate closeN < n check. openN never exceeds n,
                # so closeN < openN already keeps closeN within n.

                # Opening is limited by how many you have left. Closing is limited by how many are still open.
        


        # Why two ifs, not if / else_>

                # At "(" with n = 2, both moves are legal:
                #     add "(" → "((" → "(())"
                #     add ")" → "()" → "()()"

                # With elif, the second branch would be tried only when the first wasn't
                # allowed. You'd get just ["(())"] and miss "()()".

                # Each if is a separate branch of the decision tree. Backtracking has to explore every legal choice.

        

        # What needs undoing and what doesn't ->

                # combo is one shared list, so every append needs a pop.

                # openN + 1 creates a new value for the next call. This call's openN never
                # changes, so there's nothing to undo.

                # If you wrote openN += 1 before the call, you'd need openN -= 1 after it.
                # Otherwise the closeN < openN check below would use the wrong count.
        


        # Why there's no .copy() here ->

                # "".join(combo) builds a brand new string, and strings can't be changed.
                # Later pops on combo can't affect it.

                # In Combination Sum II you stored the list itself, so you needed .copy().

                # join already gives you a snapshot, so it does the job of .copy().

        

        # Why there are no duplicates to skip ->

                # Two sibling branches always differ in the character they add at that
                # position: one adds "(", the other adds ")". Two different paths can
                # therefore never produce the same string.

                # Combination Sum II needed i > start because two siblings could add the
                # SAME value. That can't happen here.

                # You need a skip rule only when sibling branches can make the same choice.










