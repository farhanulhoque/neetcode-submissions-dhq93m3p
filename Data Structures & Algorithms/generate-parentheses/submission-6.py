class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        result = []
        combo = []

        def backtrack(openP, closeP):
            if openP == closeP == n:
                result.append("".join(combo))
                return
            
            if openP < n:
                combo.append("(")
                backtrack(openP + 1, closeP)
                combo.pop()
            
            if closeP < openP:
                combo.append(")")
                backtrack(openP, closeP + 1)
                combo.pop()
        
        backtrack(0, 0)
        return result