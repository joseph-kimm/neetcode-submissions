class Solution:
    def removeAlmostEqualCharacters(self, word: str) -> int:
        # i don't actually have to switch
        i = 1
        changes = 0
        while i < len(word):

            # almost equal
            if abs(ord(word[i]) - ord(word[i-1])) <= 1:
                
                changes += 1
                i+= 1

            i+= 1

        return changes






        
