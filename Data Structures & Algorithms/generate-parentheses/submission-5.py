class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        # This is to collect all valid parentheses strings
        result = []
        # This is the string being built (a list of chars, joined at the end)
        combo = []

        # Helper: openP = opens used so far, closeP = closes used so far
        def backtrack(openP, closeP):
            # Success: used all n opens and all n closes → string is complete and valid → record it
            if openP == closeP == n:
                result.append("".join(combo))
                return
            
            # Rule 1: can we add "("? Only if we haven't used all n opens
            if openP < n:
                # Add "(", recurse (one more open), then undo
                combo.append("(")
                backtrack(openP + 1, closeP)
                combo.pop()
            
            # Rule 2: can we add ")"? Only if there's an unmatched open
            if closeP < openP:
                # Add ")", recurse (one more close), then undo
                combo.append(")")
                backtrack(openP, closeP + 1)
                combo.pop()
        
        # Start with 0 opens, 0 closes
        backtrack(0, 0)
        # Return all valid strings
        return result

        
        # TC: O(4ⁿ / √n) -> The number of valid parentheses strings is the nth Catalan number, C(n) ≈ 4ⁿ / (n^1.5 · √π). For each valid string we do "".join(stack), costing O(n). So total ≈ O(n · 4ⁿ / n^1.5) = O(4ⁿ / √n). The pruning is what keeps us near the Catalan count rather than 2^(2n): we only build valid strings, not all possible ( / ) strings.
        # SC: O(n) ->  recursion depth = 2n (one frame per character placed) → O(n) stack. The `stack` list holds at most 2n characters → O(n). O(n) extra space, not counting stored results.
        
        # What's a Catalan Number? -> A Catalan number is the nth term of the sequence 1, 1, 2, 5, 14, 42, .... It counts the valid parentheses strings for n pairs exactly: n=2 gives C(2)=2 strings, n=3 gives C(3)=5, and so on. So when we say "there are Catalan-many valid strings," we mean this specific, well-studied count. The nth Catalan number is C(n) = (2n)! / ((n+1)! · n!), which grows roughly like 4ⁿ / n^1.5. The Catalan numbers count a whole family of "nesting/balancing" structures — valid parentheses, the number of distinct binary search trees with n nodes (relevant to your Trees work), polygon triangulations, and more. Whenever you count balanced or non-crossing arrangements, Catalan numbers tend to appear.


        # Solution Description: Unlike the previous problems (which picked elements from an array), here each step chooses one of two characters: ( or ). The art is knowing when each is allowed, so we only ever build valid strings. Two rules govern the choices, tracked by counts of open and close parentheses used so far: 1. We can add ( as long as we haven't used all n opens (open < n). 2. We can add ) only if it would have a matching open before it (close < open). We build the string character by character, applying these rules to decide which additions are legal. When the string reaches length 2n (all n pairs placed), it's a complete valid string. The constraints prune invalid paths before we explore them — so we never generate a malformed string in the first place.


        # ----- Deep Dive -----

        # Why two counters are enough (def backtrack(openN, closeN)) -> 

                # 










