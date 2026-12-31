class Solution:
    def decodeString(self, s: str) -> str:
        
        stack = []

        for c in s:

            if c != ']':
                stack.append(c)
                continue

            sub = []
            while stack[-1] != '[':
                sub.append(stack.pop())

            sub.reverse()
            string = ''.join(sub)

            stack.pop()

            k = 0
            digit = 1
            while stack and stack[-1].isnumeric():
                k += digit * int(stack.pop())
                digit *= 10

            for i in range(k):
                stack.append(string)

        return ''.join(stack)

            



                