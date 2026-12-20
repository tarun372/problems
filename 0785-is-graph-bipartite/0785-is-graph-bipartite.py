from collections import deque


class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        n = len(graph)
        # 0 = uncolored, 1 = set A, -1 = set B
        color = [0] * n

        for start in range(n):
            if color[start] != 0:
                continue

            # Assign color BEFORE enqueueing so every node is queued at most once
            color[start] = 1
            queue = deque([start])

            while queue:
                node = queue.popleft()
                for neighbor in graph[node]:
                    if color[neighbor] == 0:
                        color[neighbor] = -color[node]
                        queue.append(neighbor)
                    elif color[neighbor] == color[node]:
                        # Edge connects two nodes in the same set -> odd cycle
                        return False

        return True