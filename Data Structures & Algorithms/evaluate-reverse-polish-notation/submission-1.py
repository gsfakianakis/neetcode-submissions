# DO I have to check for valid input ?
# Invalida chars? 
# To check
#Are operators only 4 ?


def do_math(n1,n2,operator):
    if operator == '+':
        return n1+n2
    elif operator == '-':
        return n1-n2
    elif operator == '*':
        return n1*n2
    elif operator == '/':
        return int(n1/n2)

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ['+','-','*','/']
        stk = []

        for c in tokens:
            if c not in operators:
                stk.append(int(c))
            else:
                n2 = stk.pop()
                n1 = stk.pop()
                res = do_math(n1,n2,c)
                stk.append(res)
        
        return stk.pop()

                



        