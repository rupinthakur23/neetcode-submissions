class Solution:
    def totalNQueens(self, n: int) -> int:
        colSet, posDiag, negDiag = set(), set(), set()
        result = 0
        board = [['.' * n for _ in range(n)]]

        def backtracking(r):
            nonlocal result
            if r == n:
                result +=1
                return
            
            for c in range(n):
                if c in colSet or (r + c) in posDiag or (r - c) in negDiag:
                    continue
                colSet.add(c)
                posDiag.add(r + c)
                negDiag.add(r - c)
                backtracking(r + 1)
                colSet.remove(c)
                posDiag.remove(r + c)
                negDiag.remove(r - c)

        backtracking(0)
        return result