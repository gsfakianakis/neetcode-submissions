# positive nums
# if empty list return []
# 
#
#
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        if not temperatures:
            return []
        stk = []
        res = [0] * len(temperatures)
        n = len(temperatures)

        stk.append((0,temperatures[0]))

        for i in range(1,n):
            t = temperatures[i]
            i_stk, t_stk = stk[-1]
            if t_stk >= t:
                stk.append((i,t))
            if t > t_stk:
                while stk and stk[-1][1] < t:
                    last_i, last_k = stk.pop()
                    res[last_i] = i-last_i
                stk.append((i,t))
            
        return res

            
                
                

        
        