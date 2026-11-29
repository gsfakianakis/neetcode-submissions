def get_sq_sum(num):
    summ = 0
    while num:
        digit = num % 10
        num = num // 10
        summ += digit**2
    return summ


class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        modified_number = get_sq_sum(n)

        while modified_number != 1:
            if modified_number in seen:
                return False
            seen.add(modified_number)

            modified_number = get_sq_sum(modified_number)
        
        return True


        