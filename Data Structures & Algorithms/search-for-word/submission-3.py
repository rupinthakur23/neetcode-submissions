class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        visited = set()

        def dfs(r,c,targetIndex):
            if min(r,c) < 0 or r >= ROWS or c >= COLS or (r,c) in visited or board[r][c] != word[targetIndex]:
                return False
            
            targetIndex +=1
            
            if targetIndex == len(word):
                return True
            
            visited.add((r,c))

            flag = (dfs(r + 1, c, targetIndex) or dfs(r - 1, c, targetIndex) or dfs(r, c + 1, targetIndex) or dfs(r, c - 1, targetIndex))

            visited.remove((r,c))

            return flag

        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r,c,0):
                    return True
        return False
