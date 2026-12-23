class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        pacificQueue, atlanticQueue  = deque(), deque()
        pacificVisited, atlanticVisited = set(), set()
        def add(i, j, visited, queue):
            queue.append((i,j))
            visited.add((i,j))

        for row in range(ROWS):
            add(row, 0, pacificVisited, pacificQueue)
            add(row, COLS - 1, atlanticVisited, atlanticQueue)

        for col in range(COLS):
            add(0, col, pacificVisited, pacificQueue)
            add(ROWS - 1, col, atlanticVisited, atlanticQueue)
        
        directions = [[1,0], [-1,0], [0,1], [0,-1]]

        def bfs(visited, queue):
            while queue:
                for _ in range(len(queue)):
                    row, col = queue.popleft()

                    for dr, dc in directions:
                        newRow, newCol = row + dr, col + dc

                        if min(newRow, newCol) < 0 or newRow >= ROWS or newCol >= COLS or heights[newRow][newCol] < heights[row][col] or (newRow, newCol) in visited:
                            continue
                        queue.append((newRow,newCol))
                        visited.add((newRow,newCol)) 
        bfs(pacificVisited, pacificQueue)
        bfs(atlanticVisited, atlanticQueue)
        result = []
        for i in range(ROWS):
            for j in range(COLS):
                if (i,j) in pacificVisited and (i,j) in atlanticVisited:
                    result.append([i,j])
        return result
        