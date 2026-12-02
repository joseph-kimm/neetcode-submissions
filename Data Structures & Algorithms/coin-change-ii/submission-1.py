class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        n = len(coins)
        coins.sort()
        dp = [[-1] * (amount+1) for _ in range(n+1)]

        def dfs(i,a):

            if a == 0:
                return 1

            if i >= n:
                return 0

            if dp[i][a] != -1:
                return dp[i][a]

            res = 0
            res = dfs(i+1,a)

            if a >= coins[i]:
                res += dfs(i,a-coins[i])

            dp[i][a] = res

            return res

        return dfs(0,amount)
            
        