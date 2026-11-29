def bin_search(arr, target):
    n = len(arr)
    l = 0
    r = n -1

    while l<=r:
        m = l + (r-l)//2
        if target == arr[m]:
            return m
        elif target < arr[m]:
            r = m-1
        else:
            l = m + 1
    return -1

def bin_search_ub(arr, target):
    n = len(arr)
    l = 0
    r = n -1

    while l<r:
        m = l + (r-l)//2
        if arr[m-1] < target and target <= arr[m]:
            return m
        
        if target < arr[m]:
            r = m
        else:
            l = m + 1
    return l



class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix:
            return False

        m = len(matrix) # rows
        n = len(matrix[0]) #cols

        l,r = 0, m*n -1

        while l <= r:
            mid = l + (r-l)//2
            row = mid//n
            col = mid % n
            if target < matrix[row][col]:
                r = mid -1
            elif target > matrix[row][col]:
                l = mid + 1
            else:
                return True
        return False
        