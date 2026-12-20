class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        total = 0

        for i in range(n):
            current_max = nums[i]
            current_min = nums[i]
            for j in range(i, n):
                current_max = max(nums[j], current_max)
                current_min = min(nums[j], current_min)

                total += current_max - current_min

        return total
