class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        l = 1
        
        curr = nums[0]

        for r in range(1,len(nums)):

            if curr != nums[r]:

                nums[l] = nums[r]
                curr = nums[r]
                l+=1 
            
        return l
        