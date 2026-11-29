class Solution:
    def hammingWeight(self, n: int) -> int:
        counter = 0
        for i in range(32):
            mask = 1<<i
            result = mask & n
            if (result & mask) !=0:
                counter += 1
        
        return counter

        