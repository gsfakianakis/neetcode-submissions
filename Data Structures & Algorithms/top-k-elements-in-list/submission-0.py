class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import defaultdict

        hm = defaultdict(int)
        frq = [[] for i in range(len(nums) + 1)]

        for i in nums:
            hm[i] +=1

        for num, fr in hm.items():
            frq[fr].append(num)

        res = []

        for fi in range(len(frq)-1, 0, -1):
            for num in frq[fi]:
                res.append(num)
                if len(res) == k:
                    return res

        