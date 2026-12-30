class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:

        nums.sort()
        res = []

        for i in range(len(nums)):

            if i > 0 and nums[i] == nums[i-1]:
                continue 

            for j in range(i+1,len(nums)):

                if j > i+1 and nums[j] == nums[j-1]:
                    continue

                double = nums[i] + nums[j]

                l = j+1
                r = len(nums) - 1

                while l < r:
                    total = nums[l] + nums[r] + double

                    if total == target:

                        res.append([nums[i], nums[j], nums[l], nums[r]])
                        l += 1
                        r -= 1

                        while r > l and nums[r] == nums[r+1]:
                            r-=1

                    elif total > target:
                        r-=1

                    else:
                        l+= 1

        return res
                     
        