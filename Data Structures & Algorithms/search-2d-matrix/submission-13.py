class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        rows, cols = len(matrix), len(matrix[0])

        left, right = 0, (rows * cols) - 1

        while left <= right:

            mid = left + (right - left) // 2

            r, c = mid // cols, mid % cols
            val = matrix[r][c]

            if target == val:
                return True
            
            if target < val:
                right = mid - 1
            else:
                left = mid + 1
        
        return False