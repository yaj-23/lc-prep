# Time/space: O(1) fixed 9x9; generalized O(n^2) time and space
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        # Each row, column and 3x3 box has its own set to detect duplicates.
        row_map = {}
        col_map = {}
        box_map = {}

        for row in range(len(board)):
            row_map[row] = set()
        for col in range(len(board[0])):
            col_map[col] = set()
        for row in range(3):
            for col in range(3):
                box_map[(row, col)] = set()

        for row in range(len(board)):
            for col in range(len(board[row])):
                value = board[row][col]
                if value != '.':
                    # Integer division maps a cell to its 3x3 box.
                    box_key = (row//3, col//3)
                    if value in box_map[box_key] or value in row_map[row] or value in col_map[col]:
                        return False
                    else:
                        # Record the value for future duplicate checks.
                        box_map[box_key].add(value)
                        row_map[row].add(value)
                        col_map[col].add(value)
        return True
