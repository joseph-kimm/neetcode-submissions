class FreqStack:

    def __init__(self):

        self.count = dict()
        self.stacks = dict()
        self.mFreq = 0

    def push(self, val: int) -> None:

        self.count[val] = self.count.get(val, 0) + 1

        self.mFreq = max(self.mFreq, self.count[val])

        if not self.count[val] in self.stacks:
            self.stacks[self.count[val]] = []

        self.stacks[self.count[val]].append(val)
        return
        
    def pop(self) -> int:

        val = self.stacks[self.mFreq].pop()
        self.count[val] -= 1

        if len(self.stacks[self.mFreq]) == 0:
            self.mFreq -= 1
        
        return val
        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()