class MinStack:
    # constructor
    def __init__(self):
        self.stack = []
        self.minstack = []
    
    # pop, top and getMin will always be called on non-empty stacks.

    def push(self, val: int) -> None:
        # push the element on top of the stack (of given MinStack object)
        self.stack.append(val)
        # if the min stack is empty append
        if (self.minstack == []):
            self.minstack.append(val)
        # select the minimum for this level
        else:
            self.minstack.append(min(val, self.minstack[-1])) 

    def pop(self) -> None:
        self.stack.pop()
        self.minstack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minstack[-1]