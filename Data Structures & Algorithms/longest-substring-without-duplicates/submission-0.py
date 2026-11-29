class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        res = 0
        sett = set()

        for r in range(len(s)):
            c = s[r]
            while c in sett:
                sett.remove(s[l])
                l+=1
            sett.add(c)

            w = r-l +1
            res = max(res, w)

        return res


        