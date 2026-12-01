class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        indicesMap = {}

        for i, num in enumerate(nums):
            diff = target - num
            if diff in indicesMap:
                return [indicesMap[diff], i]
            indicesMap[num] = i