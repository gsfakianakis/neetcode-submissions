class Solution:
    def isValid(self, s: str) -> bool:

        c2o = { ')': '(', '}':'{', ']': '['}
        stk = []

        for c in s:
            if c in c2o:
                if stk and stk[-1] == c2o[c]:
                    stk.pop()
                else:
                    return False
            else:            
                stk.append(c)
        

        if stk:
            return False
        else:
            return True


        