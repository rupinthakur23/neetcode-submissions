class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [['.'] * n for i in range(n)]
        posDiganol, negDiganol, col = set(), set(), set()
        result = []

        def backtracking(r):
            if r == n:
                copyResult = ["".join(row) for row in board]
                result.append(copyResult)
                return
            if r >=n:
                return
            
            for c in range(n):
                if c in col or (r - c) in negDiganol or (r  + c) in posDiganol:
                    continue
                
                col.add(c)
                posDiganol.add(r + c)
                negDiganol.add(r -c)
                board[r][c] = 'Q'
                backtracking(r + 1)
                col.remove(c)
                posDiganol.remove(r + c)
                negDiganol.remove(r -c)
                board[r][c] = '.'

        backtracking(0)
        return result
