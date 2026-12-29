class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # check rows
        for i in range(len(board[0])):
            seen = set()
            for j in range(len(board[0])):
                if board[i][j] == ".":
                    continue 
                if board[i][j] in seen:
                    return False
                seen.add(board[i][j])
       

        # check columns
        for i in range(len(board[0])):
            seen = set()
            for j in range(len(board[0])):
                if board[j][i] == ".":
                    continue 
                if board[j][i] in seen:
                    return False
                seen.add(board[j][i])
        
        # check 3 x 3:
        for square in range(9):
            seen = set()
            for i in range(3):
                for j in range(3):
                    row = (square // 3) * 3 + i
                    col = (square % 3) * 3 + j

                    if board[row][col] == ".":
                        continue
                    if board[row][col] in seen:
                        return False
                    seen.add(board[row][col])


        
        return True
                