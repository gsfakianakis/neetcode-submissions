class MinStack:

    def __init__(self):
        self.stk =[]
        self.minstk=[]
        

    def push(self, val: int) -> None:
        self.stk.append(val)
        if self.minstk:
            val_to_push = min(self.getMin(), val)
        else:
            val_to_push = val
        self.minstk.append(val_to_push)

    def pop(self) -> None:
        self.minstk.pop()
        return self.stk.pop()

    def top(self) -> int:
        return self.stk[-1]
        

    def getMin(self) -> int:
        return self.minstk[-1]
        
