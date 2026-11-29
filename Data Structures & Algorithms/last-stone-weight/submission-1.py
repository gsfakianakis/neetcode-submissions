class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        negated_stones = [-s for s in stones]
        heapq.heapify(negated_stones)

        while len(negated_stones) > 1:
            large_stone = - heapq.heappop(negated_stones)
            small_stone = - heapq.heappop(negated_stones)

            # smash

            if large_stone == small_stone:
                continue
            
            new_stone = large_stone - small_stone
            heapq.heappush(negated_stones, -new_stone)
        
        return -negated_stones[0] if negated_stones else 0
        