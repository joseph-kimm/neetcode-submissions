class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:

        dp = {}
        n = len(nums)

        def dfs(i,a):

            if i == n:
                if a == target:
                    return 1

                else:
                    return 0

            if (i,a) in dp:
                return dp[(i,a)]

            res = dfs(i+1,a - nums[i])
            res += dfs(i+1,a + nums[i])

            dp[(i,a)] = res

            return res

        return dfs(0,0)
        