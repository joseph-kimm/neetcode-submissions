class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        prefixSum = dict()
        res = 0

        # to do the base case of not subtracting any prefix
        prefixSum[0] = 1

        total = 0

        for i in range(len(nums)):

            total += nums[i]

            if total - k in prefixSum:
                res += prefixSum[total - k]

            prefixSum[total] = prefixSum.get(total,0) + 1

        return res
        