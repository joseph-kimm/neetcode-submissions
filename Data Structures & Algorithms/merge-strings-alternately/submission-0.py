class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        word1 = list(word1)
        word2 = list(word2)

        one = 0
        two = 0

        res = []

        while one < len(word1) and two < len(word2):

            res.append(word1[one])
            res.append(word2[two])

            one+=1
            two+=1

        res.extend(word1[one:])
        res.extend(word2[two:])

        return ''.join(res)
