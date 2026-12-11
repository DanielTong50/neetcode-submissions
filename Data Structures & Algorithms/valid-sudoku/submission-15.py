class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for x in range(9):
            column_count = set()
            for y in range(9):
                if board[x][y] == '.':
                    continue
                if board[x][y] in column_count:
                    return False
                else:
                    column_count.add(board[x][y])
        for y in range(9):
            row_count = set()
            for x in range(9):
                if board[x][y] == '.':
                    continue
                if board[x][y] in row_count:
                    return False
                else:
                    row_count.add(board[x][y])
        x = 0
        y = 0
        while x < 9:
            while y < 9:
                box_count = set()
                for temp_x in range(x, x+3, 1):
                    for temp_y in range(y, y+3,1):
                        if board[temp_x][temp_y] in box_count and board[temp_x][temp_y] != ".":
                            return False
                        else: 
                            box_count.add(board[temp_x][temp_y])
                y+=3
            x+=3
            y = 0
        return True

                
                    
                    
                