class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        count = 0

        def dfs(r, c):
            # check bounds
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return 
            
            # stop exploring
            if grid[r][c] == "0" or (r, c) in visited:
                return
            
            visited.add((r, c))

            dfs(r, c + 1) # right
            dfs(r + 1, c) # down
            dfs(r, c - 1) # left
            dfs(r - 1, c) # up
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r, c) not in visited:
                    count += 1
                    dfs(r, c) # explores one island

        return count
                