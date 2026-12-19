class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        curr_rotten = []
        fresh = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    curr_rotten.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1

        if fresh == 0:
            return 0

        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        minutes = 0

        while curr_rotten and fresh > 0:
            next_rotten = []
            for r, c in curr_rotten:
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        next_rotten.append((nr, nc))

            curr_rotten = next_rotten
            minutes += 1

        return minutes if fresh == 0 else -1