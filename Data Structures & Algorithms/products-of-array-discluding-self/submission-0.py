class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        len_nums = len(nums)
        left_prod = [1]*len_nums
        right_prod = [1]*len_nums
        res = [0]*len_nums

        for i in range(1, len_nums):
            left_prod[i] = left_prod[i-1] * nums[i-1]

        for i in range(len_nums-1 -1, -1, -1):
            right_prod[i] = right_prod[i+1] * nums[i+1]

        for i in range(len_nums):
            res[i] = left_prod[i]*right_prod[i]

        return res