class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        queue = deque()
        visited = set()
        freshFruits = 0
        directions = [[1,0], [-1,0], [0, -1], [0,1]]
        time = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    visited.add((r,c))
                    queue.append((r,c))
                if grid[r][c] == 1:
                    freshFruits +=1
        
        while queue and freshFruits:
            for _ in range(len(queue)):
                r, c = queue.popleft()

                for dr, dc in directions:
                    newRow, newCol = r + dr, c + dc

                    if min(newRow, newCol) < 0 or newRow >= ROWS or newCol >= COLS or grid[newRow][newCol] in visited or grid[newRow][newCol] in [0,2]:
                        continue
                    grid[newRow][newCol] = 2
                    visited.add((newRow, newCol))
                    queue.append((newRow, newCol))
                    freshFruits -=1
            time +=1
        
        return -1 if freshFruits else time



