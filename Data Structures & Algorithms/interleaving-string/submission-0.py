class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        
        if len(s3) != len(s1) + len(s2):
            return False

        dp = [[-1] * (len(s2) + 1) for _ in range(len(s1) + 1)]

        def dfs(i,j):

            if i+j >= len(s3):
                return True

            if dp[i][j] != -1:
                return dp[i][j]

            res = False

            if i < len(s1) and s3[i+j] == s1[i]:
                res = res or dfs(i+1,j)
                
            if j < len(s2) and s3[i+j] == s2[j]:
                res = res or dfs(i,j+1)

            dp[i][j] = res
            return res

        return dfs(0,0)

        

        
