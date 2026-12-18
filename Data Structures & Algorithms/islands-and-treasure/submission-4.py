class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        queue = deque()
        visited = set()


        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    queue.append((r,c))
                    visited.add((r,c))

        step = 1
        directions = [[0,1], [-1,0], [0, -1], [1, 0]]

        while queue:
            for _ in range(len(queue)):
                r,c = queue.popleft()

                for dr, dc in directions:
                    newRow, newCol = r + dr, c + dc

                    if min(newRow, newCol) < 0 or newRow >= ROWS or newCol >= COLS or (newRow, newCol) in visited:
                        continue
                    
                    if grid[newRow][newCol] not in [-1, 0]:
                        grid[newRow][newCol] = step
                        queue.append((newRow,newCol))
                        visited.add((newRow,newCol))
            
            step +=1

        
        