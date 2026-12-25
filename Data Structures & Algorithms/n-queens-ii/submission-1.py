class Solution:
    def totalNQueens(self, n: int) -> int:
        colSet, posDiag, negDaig = set(),set(),set()
        board = [['.'] * n for _ in range(n)]
        result = 0

        def backtracking(r):
            nonlocal result

            if r == n:
                result +=1
                return
            
            for c in range(n):
                if c in colSet or (r + c) in posDiag or (r - c) in negDaig:
                    continue
                
                colSet.add(c)
                posDiag.add(r + c)
                negDaig.add(r - c)

                backtracking(r + 1)
                colSet.remove(c)
                posDiag.remove(r + c)
                negDaig.remove(r - c)

        backtracking(0)
        return result
