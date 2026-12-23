class Solution:
    def maximumProduct(self, nums: List[int]) -> int:

        nums.sort()

        maxi = nums[-1] * nums[-2] * nums[-3]
        mini = nums[0] * nums[1] * nums[-1]

        return max(maxi, mini)

            

            
        
