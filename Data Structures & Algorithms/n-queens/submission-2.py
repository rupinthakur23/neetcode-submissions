class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        board = [['.'] * n for _ in range(n)]
        colSet, posDiag, negDiag = set(), set(), set()
        result = []
        def backtracking(r):
            if r == n:
                copyResult = ["".join(row) for row in board]
                result.append(copyResult)
                return 
            
            for c in range(n):
                if c in colSet or (r + c) in posDiag or (r - c) in negDiag:
                    continue
                colSet.add(c)
                posDiag.add(r + c)
                negDiag.add(r - c)
                board[r][c] = 'Q'
                backtracking(r + 1)
                colSet.remove(c)
                posDiag.remove(r + c)
                negDiag.remove(r - c)
                board[r][c] = '.'


        backtracking(0)
        return result