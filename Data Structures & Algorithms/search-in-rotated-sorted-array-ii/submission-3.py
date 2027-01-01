class Solution:
    def search(self, nums: List[int], target: int) -> bool:

        l = 0
        r = len(nums) -1

        while l <= r:

            m = l + (r-l) // 2

            if nums[m] == target:
                return True

            # right is sorted
            if nums[m] < nums[r]:

                if nums[m] < target <= nums[r]:
                    l = m + 1
                
                else:
                    r = m - 1

            # left is sorted
            elif nums[m] > nums[r]:

                if nums[l] <= target < nums[m]:
                    r = m - 1

                else:
                    l = m + 1

            else:
                r-= 1

        return False




        
