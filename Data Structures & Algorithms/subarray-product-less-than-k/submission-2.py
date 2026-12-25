class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:

        product = 1
        l = 0 
        res = 0
        for r in range(len(nums)):

            product = product * nums[r] 

            while product >= k and l < len(nums):
                product = product / nums[l]
                l+= 1

            res += max(0,r - l + 1)

        return res

            



        

            

