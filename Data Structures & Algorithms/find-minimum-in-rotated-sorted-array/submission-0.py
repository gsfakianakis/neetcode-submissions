class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        last_el = nums[-1]

        bin_nums = [ True if nums[i] <= last_el else False for i in range(n)]

        l = 0
        r = n -1

        while l<r: # Check that
            m = l + (r-l)//2

            if bin_nums[m]:
                r = m
            else:
                l = m + 1
            
        return nums[l]
        