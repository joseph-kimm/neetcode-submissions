class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        left = 0
        right = len(matrix) * len(matrix[0]) -1
        cols = len(matrix[0])

        while left <= right:

            m = left + (right - left) // 2

            r = m // cols
            c = m % cols

            if matrix[r][c] == target:
                return True

            elif matrix[r][c] > target:
                right = m-1

            else:
                left = m+1

        return False



        