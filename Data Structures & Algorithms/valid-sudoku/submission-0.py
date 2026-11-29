from collections import defaultdict
EMPTY_CHAR = '.'
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        def get_box(box_r, box_c, n):
            box=[[0]*n for i in range(n)]
            flat_box = []
            
            for i in range(0, n):
                for j in range(0, n):
                    box[i][j] = board[box_r*3+i][box_c*3+j]
                    flat_box.append(box[i][j])
                    
            return flat_box
                

        def is_valid_block(el_list):
            hm = defaultdict(int)
            for el in el_list:
                if el != EMPTY_CHAR:
                    hm[el] += 1
                    if hm[el] > 1:
                        return False
            return True

        
        n = len(board)
        for i in range(n):

            row_i = board[i]
            column_i = [row[i] for row in board]

            if not (is_valid_block(row_i) and is_valid_block(column_i)):
                return False

        for box_r in range(0,3):
            for box_c in range(0,3):
                if not is_valid_block(get_box(box_r, box_c, 3)):
                    return False
                


        return True
        