class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        i = 0
        pre = []

        fine = True
        while fine:

            if i < len(strs[0]):
                c = strs[0][i]

            for s in strs:

                if i >= len(s) or s[i] != c:
                    fine = False
                    break

            if fine:
                pre.append(c)

            i+= 1

        if len(pre) > 0:
            return ''.join(pre)

        return ""




        