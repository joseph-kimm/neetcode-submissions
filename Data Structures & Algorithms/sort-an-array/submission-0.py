class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        def merge(left, right):

            res = []
            l = 0
            r = 0

            while l < len(left) and r < len(right):

                if left[l] <= right[r]:
                    res.append(left[l])
                    l+= 1

                else:
                    res.append(right[r])
                    r+= 1

            res.extend(left[l:])
            res.extend(right[r:])

            return res

        # merge sort
        def mergeSort(arr):

            if len(arr) <= 1:
                return arr

            m = len(arr) // 2

            left = mergeSort(arr[:m])
            right = mergeSort(arr[m:])

            return merge(left, right)

        return mergeSort(nums)

        