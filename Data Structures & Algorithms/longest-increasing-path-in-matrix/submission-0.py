class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:

        DIR = [(0,1), (1,0), (-1,0), (0,-1)]
        dp = [[-1] * len(matrix[0]) for _ in range(len(matrix))]

        def isvalid(r,c):

            if r >= len(matrix) or r < 0 or c >= len(matrix[0]) or c < 0:
                return False
            
            return True

        def dfs(r,c,prev_val):

            if not isvalid(r,c) or matrix[r][c] <= prev_val:
                return 0

            if dp[r][c] != -1:
                return dp[r][c]

            res = 1
            for i,j in DIR:
                res = max(res, dfs(r+i,c+j, matrix[r][c])+1)

            dp[r][c] = res
            return res

        for r in range(len(matrix)):
            for c in range(len(matrix[0])):
                dfs(r,c,-1)


        ans = 1
        for i in range(len(dp)):
            ans = max(ans, max(dp[i]))

        return ans

        
        