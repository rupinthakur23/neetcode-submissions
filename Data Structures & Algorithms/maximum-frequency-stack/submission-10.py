class FreqStack:

    def __init__(self):
        self.count = defaultdict(int)
        self.FreqStack = defaultdict(list)
        self.maxCount = 0
    def push(self, val: int) -> None:
        self.count[val] +=1
        count = self.count[val] 
        self.maxCount = max(self.maxCount, count)
        self.FreqStack[count].append(val)

    def pop(self) -> int:
        if self.maxCount == 0:
            return 0
        val = self.FreqStack[self.maxCount].pop()
        self.count[val] -=1
        if not self.FreqStack[self.maxCount]:
            self.maxCount -= 1
        return val

# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()