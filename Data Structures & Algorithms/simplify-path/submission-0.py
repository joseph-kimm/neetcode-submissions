class Solution:
    def simplifyPath(self, path: str) -> str:

        stack = []

        direct = path.split('/')
        
        for d in direct:

            if not d:
                continue

            elif d == '..':
                
                if stack:
                    stack.pop()

            elif d == '.':
                continue

            else:
                stack.append(d)

        return '/' + '/'.join(stack)