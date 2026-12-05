class Solution:
    def validMountainArray(self, arr: list[int]) -> bool:
        # Input: array of integers
        # Process:
        # 1. array length should be 3 or more
        # 2. to build a mountain we need to start from low and go up to reach peak
        # once at peak we go dow
        # if in any path of going up or down we change direction it is not stricly up and down mountain
        # output: boolean True or False


        # array must start with small number arr[0] < arr[1]
        # next there are a few directions
        # 1. We can stop with arr[0] < arr[1] and starting going dow arr[1] > arr[2] ...
        # 2. We can cotntinue going up until reach the peak and then arr[peak] > arr[peak+1]
        # so we have only two directions up and down,and if we add any more up or downs we faile.


        # We must start with going up!

        # going_up
        # for i in range(len(arr) - 1):
        #     if arr[i] < arr[i + 1]:
        #         going_up = True
            
        #     while going_up:

        # Maybe completely different approach with two pinters left_increasing and right_increasing
        # with their sum must be equal to to len of arr?

        n = len(arr)
        if n <= 2:
            return False

        left = 0
        right = 0

        for i in range(n - 1):
            if arr[i] < arr[i + 1]:
                left += 1
            else:
                break

        for i in range(n - 1, -1, -1):
            if arr[i] < arr[i - 1]:
                right += 1
            else:
                break
        
        if right == 0 or left == 0:
            return False

        return left + right + 1 == n



            