class Solution:
    def isValid(self, s: str) -> bool:

        hm = { ')': '(', '}':'{', ']': '['}
        stk = []

        for c in s:
            if c in [')', '}', ']']:
                if stk:
                    le = stk.pop()
                    if hm[c] != le:
                        return False
                else:
                    return False

            else:            
                stk.append(c)
        

        if stk:
            return False
        else:
            return True


        