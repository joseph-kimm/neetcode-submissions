class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        nums_set = set(nums)
        longest = 0

        while len(nums_set) > longest:

            curr = nums_set.pop()
            length = 1

            left = curr - 1

            while left in nums_set:

                nums_set.remove(left)
                length += 1
                left -=1

            right = curr + 1

            while right in nums_set:

                nums_set.remove(right)
                length += 1
                right += 1

            longest = max(longest, length)

        return longest