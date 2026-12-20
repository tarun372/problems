import heapq


class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        rows, cols = len(heights), len(heights[0])
        if rows == 1 and cols == 1:
            return 0

        effort = [[float("inf")] * cols for _ in range(rows)]
        effort[0][0] = 0
        pq = [(0, 0, 0)]  # (max_diff_so_far, row, col)
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        while pq:
            curr_eff, r, c = heapq.heappop(pq)

            # Skip stale entries pushed before a lower-effort route to (r, c) was found
            if curr_eff > effort[r][c]:
                continue

            # Exit on POP (not push) so no cheaper route to the destination can remain
            if r == rows - 1 and c == cols - 1:
                return curr_eff

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    step_diff = abs(heights[nr][nc] - heights[r][c])
                    new_eff = max(curr_eff, step_diff)
                    if new_eff < effort[nr][nc]:
                        effort[nr][nc] = new_eff
                        heapq.heappush(pq, (new_eff, nr, nc))

        return 0