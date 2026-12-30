class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        l = 0
        r = 0
        res = 0
        maxF = 0

        chars = dict()

        while r < len(s):

            chars[s[r]] = chars.get(s[r],0) + 1

            maxF = max(maxF, chars[s[r]])

            while r-l+1 - maxF > k:

                chars[s[l]] -= 1
                l+= 1

            res = max(res, r-l+1)
            r+= 1

        return res

        

            
        