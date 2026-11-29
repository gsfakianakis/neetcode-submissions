from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        def get_hash_map(mystring):
            hm = defaultdict(int)
            for c in mystring:
                hm[c] += 1
            return hm
        
        return get_hash_map(s) == get_hash_map(t)

        