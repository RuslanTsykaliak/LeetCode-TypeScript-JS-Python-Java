class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        # We know that the array is sorted meaning the first element is the smalles and the last element is the biggest
        left = 0
        right = len(numbers) - 1

        while left < right:
            # now we have a target that so if there can be two condigiong in 
            # one the sum of numbers[left] + numbers[right] will be bigger than target
            # second the sum of numbers[left] + nubers[right] will be smaller than target

            n_sum = numbers[left] + numbers[right]

            if n_sum == target:
                return [left + 1, right + 1]
            
            if n_sum < target:
                left += 1
            
            if n_sum > target:
                right -= 1
        

