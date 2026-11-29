class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1

        maxx = 0

        while l<r:
            lh = heights[l]
            rh = heights[r]
            area = (r-l) * min(lh, rh)

            maxx = max(maxx, area)

            if lh<rh:
                l+=1
            else:
                r-=1
        
        return maxx
