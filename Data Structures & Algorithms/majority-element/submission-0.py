class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        c = nums[0]
        count = 0

        for i in range(len(nums)):

            if nums[i] == c:
                count += 1

            else:
                count -= 1

            if count == 0:
                c = nums[i+1]
                count = 0
         
        return c
        