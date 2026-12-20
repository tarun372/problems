import heapq


class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        if n == 1:
            return grid[0][0]

        visited = [[False] * n for _ in range(n)]
        visited[0][0] = True
        # (max_elevation_so_far, row, col)
        pq = [(grid[0][0], 0, 0)]
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        while pq:
            curr_time, r, c = heapq.heappop(pq)

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and not visited[nr][nc]:
                    visited[nr][nc] = True
                    new_time = max(curr_time, grid[nr][nc])
                    if nr == n - 1 and nc == n - 1:
                        return new_time
                    heapq.heappush(pq, (new_time, nr, nc))

        return grid[0][0]