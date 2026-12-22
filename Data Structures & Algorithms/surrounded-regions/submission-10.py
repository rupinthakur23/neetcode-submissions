class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        queue = deque()
        visited = set()
        def add(i, j):
            if board[i][j] == 'O':
                queue.append((i,j))
                board[i][j] = 'Z'
                visited.add((i,j))

        for row in range(ROWS):
            add(row, 0)
            add(row, COLS - 1)

        for col in range(COLS):
            add(0, col)
            add(ROWS - 1, col)
        
        directions = [[1,0], [-1,0], [0,1], [0,-1]]
    
        while queue:
            for _ in range(len(queue)):
                row, col = queue.popleft()

                for dr, dc in directions:
                    newRow, newCol = row + dr, col + dc

                    if min(newRow, newCol) < 0 or newRow >= ROWS or newCol >= COLS or board[newRow][newCol] in ['X', 'Z'] or board[newRow][newCol] in visited:
                        continue
                    board[newRow][newCol] = 'Z'
                    queue.append((newRow,newCol))
                    visited.add((newRow,newCol))
        
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                if board[r][c] == 'Z':
                    board[r][c] = 'O'
        




