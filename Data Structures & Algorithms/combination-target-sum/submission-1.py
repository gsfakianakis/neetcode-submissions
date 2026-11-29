from collections import defaultdict
def get_count(subs):
    countt = [0] * 31
    for el in subs:
        countt[el] += 1
    return tuple(countt)

class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        res = list()
        subset = []
        hm_res = {}

        def dfs(subtarget):
            summ_so_far = sum(subset)
            if summ_so_far == target:
                subs = subset.copy()
                countt = get_count(subs)
                if countt not in hm_res:
                    res.append(subs)
                    hm_res[countt] = True
                    return
            if summ_so_far > target:
                return
            
            for n in nums:
                if subtarget - n >= 0:
                    subset.append(n)
                    dfs(subtarget-n)
                    subset.pop()

        
        dfs(target)
        return list(res)
        