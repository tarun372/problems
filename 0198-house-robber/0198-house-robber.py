class Solution:
    def rob(self, nums: List[int]) -> int:
        # prev2 = best up to house i - 2, prev1 = best up to house i - 1
        prev2, prev1 = 0, 0

        for num in nums:
            # Evaluate both options from the previous values before shifting forward
            prev2, prev1 = prev1, max(prev1, prev2 + num)

        return prev1