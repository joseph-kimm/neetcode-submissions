class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        l = 0 
        r = 0

        curr = 0

        length = len(nums) + 1

        while r < len(nums):

            curr += nums[r]

            while curr >= target:

                length = min(length, r-l+1)
                curr -= nums[l]
                l+= 1

            r+= 1

        if length > len(nums):
            return 0

        return length

            
        