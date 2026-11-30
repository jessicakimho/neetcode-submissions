class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # empty grid check
        if not grid or not grid[0]:
            return 0

        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        max_area = 0
        
        def dfs(r, c):
            # check bounds
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return
            
            # water or we've been here before
            if grid[r][c] == 0 or (r, c) in visited:
                return
            
            visited.add((r, c))
            self.area += 1

            dfs(r, c + 1) # right
            dfs(r + 1, c) # down
            dfs(r, c - 1) # left
            dfs(r - 1, c) # up

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r, c) not in visited:
                    self.area = 0
                    dfs(r, c) # explore one island
                    if self.area > max_area:
                        max_area = self.area
        
        return max_area
            

