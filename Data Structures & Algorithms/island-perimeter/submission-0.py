class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0

        rows , cols = len(grid) , len(grid[0])
        visited = set()
        perimeter = 0

        def dfs(r,c):
            nonlocal perimeter
            q = collections.deque()
            visited.add((r,c))
            q.append((r,c))
            while q:
                row , col = q.pop()
                directions = [[1,0],[-1,0],[0,1],[0,-1]]
                for dr , dc in directions:
                    nr , nc = dr+row , dc + col
                    if nr not in range(rows) or nc not in range(cols):
                        perimeter += 1          # edge touches water → +1
                    elif grid[nr][nc] == 0:
                        perimeter += 1          # edge touches water → +1
                    elif (nr, nc) not in visited:
                        visited.add((nr, nc))
                        q.append((nr, nc))


        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r,c) not in visited:
                    dfs(r,c)

        return perimeter