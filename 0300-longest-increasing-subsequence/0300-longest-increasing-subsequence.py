from bisect import bisect_left


class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        if not nums:
            return 0

        # tails[k] = smallest ending value of any strictly increasing
        # subsequence of length k + 1 seen so far
        tails = []

        for num in nums:
            # First index where tails[pos] >= num (keeps strict increasing order)
            pos = bisect_left(tails, num)
            if pos == len(tails):
                tails.append(num)
            else:
                tails[pos] = num

        return len(tails)