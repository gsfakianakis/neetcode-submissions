# 
from collections import defaultdict
def get_hash_map(s: str) -> Dict:
    hm = defaultdict(int)
    for c in s:
        hm[c] += 1
    return hm
    

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        hms1 = get_hash_map(s1)

        len_s1 = len(s1)
        len_s2 = len(s2)

        for l in range(len(s2)-len(s1)+1):
            r = l + len(s1)-1
            substring = s2[l:r+1]
            if hms1 == get_hash_map(substring):
                return True

        return False