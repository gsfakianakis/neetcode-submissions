class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for el in range(len(nums)+1)]

        for el in nums:
            count[el] = 1 + count.get(el,0)

        for el,f in count.items():
            freq[f].append(el)

        res = []

        for i in range(len(freq)-1, 0, -1):
            for el in freq[i]:
                res.append(el)
                if len(res) == k:
                    return res
        