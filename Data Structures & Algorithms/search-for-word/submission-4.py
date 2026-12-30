class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        visited = set()

        def dfs(r,c,i):
            if min(r, c) < 0 or r >= ROWS or c >= COLS or (r, c) in visited or board[r][c] != word[i]:
                return
            
            visited.add((r,c))
            i +=1
            
            if i == len(word):
                return True
            
            flag = dfs(r + 1, c, i) or dfs(r - 1, c, i) or dfs(r, c + 1, i) or dfs(r, c - 1, i)
            visited.remove((r,c))
            return flag

        for i in range(ROWS):
            for c in range(COLS):
                if dfs(i,c,0):
                    return True
        return False