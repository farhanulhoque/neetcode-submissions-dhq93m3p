class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        result = []
        combo = []

        def backtrack(openN, closeN):
            if openN == closeN == n:
                result.append("".join(combo))
                return 
            
            if openN < n:
                combo.append("(")
                backtrack(openN + 1, closeN)
                combo.pop()
            
            if closeN < openN:
                combo.append(")")
                backtrack(openN, closeN + 1)
                combo.pop()
        
        backtrack(0, 0)
        return result