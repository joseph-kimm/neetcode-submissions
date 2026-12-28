class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        
        n = len(nums)
        i = 0
        while i < n:

            val = nums[i]

            if i != (val - 1) and val <= n and nums[i] > 0 and nums[val-1] != val:

                nums[i] = nums[val-1]
                nums[val-1] = val

            else:
                i+= 1


        for i in range(n):

            if nums[i] - 1 != i:
                return i+1

        return n+1

