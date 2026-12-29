class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        candidates.sort()
        result = []
        comb = []

        def backtrack(start, total):
            if total == target:
                result.append(comb.copy())
                return
            
            if total > target:
                return
            
            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                comb.append(candidates[i])
                backtrack(i + 1, total + candidates[i])
                comb.pop()
        
        backtrack(0, 0)
        return result