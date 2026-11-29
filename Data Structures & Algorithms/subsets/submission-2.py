# class Solution:
#     def subsets(self, nums: List[int]) -> List[List[int]]:
#         n = len(nums)
#         res = []
#         seen_set = set()
#         level = 0


#         def backtrack(seq, level):
#             if len(seen_set) == n:
#                 res.append(seq)
#                 return
            
#             digit = nums[level]
#             seen_set.add(digit)
#             backtrack(seq, level+1)
#             backtrack(seq + [digit], level+1)
#             seen_set.remove(digit)

#         backtrack([], 0)

#         return res


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []
        subset = []

        def dfs(i):
            if i >= len(nums):
                res.append(subset.copy())
                return 
            
            subset.append(nums[i])
            dfs(i+1)
            subset.pop()
            dfs(i+1)

        dfs(0)
        return res









