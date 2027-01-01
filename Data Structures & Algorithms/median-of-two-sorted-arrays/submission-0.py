class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        if len(nums1) < len(nums2):
            A = nums1
            B = nums2

        else:
            A = nums2
            B = nums1

        total = len(nums1) + len(nums2)
        half = total // 2

        l = 0
        r = len(A) - 1

        while True:

            midA = l + (r-l) // 2
            midB = half - (midA+1) - 1

            Aleft = -9999999

            if midA >= 0:
                Aleft = A[midA]

            Bleft = -9999999
            if midB >= 0:
                Bleft = B[midB]


            Aright = 9999999

            if midA+1 < len(A):
                Aright = A[midA+1]

            Bright = 9999999

            if midB+1 < len(B):
                Bright = B[midB+1]

            # the partition is correct
            if Aleft <= Bright and Bleft <= Aright:

                if total % 2 == 1:
                    return min(Bright, Aright)

                else:
                    return (max(Aleft, Bleft) + min(Aright, Bright)) / 2

            elif Aleft > Bright:
                r = midA - 1

            else:
                l = midB + 1

        

        