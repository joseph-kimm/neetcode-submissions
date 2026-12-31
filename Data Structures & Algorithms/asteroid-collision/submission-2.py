class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:

        stack = []

        for ast in asteroids:

            stack.append(ast)

            while len(stack) >= 2 and (stack[-2] > 0) and (stack[-1] < 0):
                
                a = stack.pop()
                b = stack.pop()

                if abs(a)> abs(b):
                    stack.append(a)

                elif abs(a) < abs(b):
                    stack.append(b)

            

        return stack
        