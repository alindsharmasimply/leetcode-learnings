from math import inf


class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        prefix = 0
        suffix = sum(nums)
        min_avg_difference = inf
        n = len(nums)
        ans = -1

        for i, num in enumerate(nums):
            prefix += num
            suffix -= num

            prefix_avg = prefix // (i + 1)
            suffix_avg = 0 if n - 1 == i else suffix // (n - i - 1)

            abs_diff = abs(prefix_avg - suffix_avg)

            if min_avg_difference > abs_diff:
                min_avg_difference = abs_diff
                ans = i

        return ans
