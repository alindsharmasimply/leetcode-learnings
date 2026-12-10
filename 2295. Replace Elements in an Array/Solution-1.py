class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        nums_index = {}
        for i, num in enumerate(nums):
            nums_index[num] = i
        for op in operations:
            nums[nums_index[op[0]]] = op[1]
            nums_index[op[1]] = nums_index[op[0]]
        return nums
