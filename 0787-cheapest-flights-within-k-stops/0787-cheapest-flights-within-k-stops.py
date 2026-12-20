class Solution:
    def findCheapestPrice(
        self, n: int, flights: List[List[int]], src: int, dst: int, k: int
    ) -> int:
        INF = float("inf")
        dist = [INF] * n
        dist[src] = 0

        # At most k intermediate stops means at most k + 1 flights (edges)
        for _ in range(k + 1):
            # Snapshot previous round so updates don't cascade within one iteration
            prev = dist[:]
            updated = False

            for u, v, price in flights:
                if prev[u] != INF and prev[u] + price < dist[v]:
                    dist[v] = prev[u] + price
                    updated = True

            if not updated:
                break

        return -1 if dist[dst] == INF else dist[dst]     