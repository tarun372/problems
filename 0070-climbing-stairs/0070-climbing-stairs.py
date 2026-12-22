class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 1:
            return 1

        # (countWays(0), countWays(1)) — shifted one step ahead of fib's (0, 1)
        a, b = 1, 1

        for _ in range(2, n + 1):
            a, b = b, a + b

        return b