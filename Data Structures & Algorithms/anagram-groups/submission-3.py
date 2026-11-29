from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        def get_hashmap(st):
            hashmap_st = defaultdict(int)
            for char in st:
                hashmap_st[char] += 1
            return hashmap_st

        def get_counter(st):
            counter = [0]*26
            for char in st:
                counter[ord(char)-ord('a')] += 1
            return counter
        
        list_all = defaultdict(list)

        for st in strs:
            counter = get_counter(st)
            list_all[tuple(counter)].append(st)

        return list(list_all.values())

        