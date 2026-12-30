class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        
        for i in range(m-1,-1,-1):
            nums1[i+n] = nums1[i]

        one = n
        two = 0
        i = 0

        while one < (n+m) and two < n:

            if nums2[two] > nums1[one]:

                nums1[i] = nums1[one]
                one+=1

            else:
                nums1[i] = nums2[two]
                two+=1
            
            i+= 1

        while two < n:

            nums1[i] = nums2[two]
            two+=1
            i+=1

        return

                