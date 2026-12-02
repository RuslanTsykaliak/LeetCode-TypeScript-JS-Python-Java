class Solution:
    def validMountainArray(self, arr: list[int]) -> bool:
        n = len(arr)
        i = 0

        # climb while strictly increasing
        while i + 1 < n and arr[i] < arr[i + 1]:
            i += 1

        # peak can't be the first or last element
        if i == 0 or i == n - 1:
            return False
        
        # descend while strictly decreasing
        while i + 1 < n and arr[i] > arr[i + 1]:
            i += 1
        
        # valid only if we walked all the way to the end
        return i == n - 1