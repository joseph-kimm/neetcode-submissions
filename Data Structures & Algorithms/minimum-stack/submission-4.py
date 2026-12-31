class MinStack:

    def __init__(self):

        self.s = []
        
    def push(self, val: int) -> None:

        if len(self.s) == 0:
            self.s.append((val,val))

        else:
            self.s.append((val, min(val, self.s[-1][1])))

        return         

    def pop(self) -> None:

        val,min_val = self.s.pop()
        return val
        
    def top(self) -> int:
        
        return self.s[-1][0]

    def getMin(self) -> int:

        return self.s[-1][1]
        
