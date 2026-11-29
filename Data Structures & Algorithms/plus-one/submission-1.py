class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = len(digits)
        carry = 1
        i = -1

        while n + i >= 0 and carry == 1:
            if digits[i] == 9:
                digits[i] = 0
                i -= 1
                # carry remains 1
            else:
                digits[i] += 1
                carry = 0
        
        if carry:
            digits = [1] + digits


        return digits

        # while n + i >= 0 and digit[i] == 10:
        #     digit[i] = 0
        #     i -= 1
        #     digit[i] += 1
