class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:

        l = max(nums)
        r = sum(nums)
        res = r

        while l <= r:

            m = l + (r - l) // 2

            curr = 0
            count = 1
            for num in nums:

                if curr + num > m:

                    count+=1
                    curr=0

                curr+=num

            if count > k:
                l = m+1

            else:
                r = m-1
                res=min(res,m)

        return res

                

                


        