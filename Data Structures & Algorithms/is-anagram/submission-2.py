from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
            
        hashmap_s = defaultdict(int)
        for char in s:
            hashmap_s[char] += 1

        hashmap_t = defaultdict(int)
        for char in t:
            hashmap_t[char] += 1

        if hashmap_s == hashmap_t:
            return True
        else:
            return False

                