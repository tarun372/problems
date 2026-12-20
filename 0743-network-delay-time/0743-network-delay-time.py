import heapq


class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n + 1)]
        for u, v, w in times:
            # Directed edge: signal travels only from u -> v
            adj[u].append((v, w))

        dist = [float("inf")] * (n + 1)
        dist[k] = 0
        pq = [(0, k)]  # (elapsed_time, node)

        while pq:
            d, u = heapq.heappop(pq)

            # Skip stale entries pushed before a faster route to u was found
            if d > dist[u]:
                continue

            for v, w in adj[u]:
                new_time = d + w
                if new_time < dist[v]:
                    dist[v] = new_time
                    heapq.heappush(pq, (new_time, v))

        # Ignore index 0 because nodes are labeled 1..n
        ans = max(dist[1:])
        return -1 if ans == float("inf") else ans