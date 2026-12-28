class Solution:
    def numDistinct(self, s: str, t: str) -> int:

        memo = [[-1] * len(t) for _ in range(len(s))]

        def recursion(i,j):

            if j == len(t):
                return 1

            if i == len(s):
                return 0

            if memo[i][j] != -1:
                return memo[i][j]

            res = recursion(i+1,j)

            if s[i] == t[j]:
                res += recursion(i+1,j+1)

            memo[i][j] = res
            return res

        return recursion(0,0)
        