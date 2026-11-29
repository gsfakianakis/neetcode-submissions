class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        from collections import defaultdict

        hm = defaultdict(int)
        print(hm)

        for i in nums:
            hm[i] += 1
            if hm[i]>1:
                return True

        return False
        