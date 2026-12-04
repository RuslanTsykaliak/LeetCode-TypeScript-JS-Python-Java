class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        # Input: a string consisting of lowercase English letters.
        #
        # Process:
        # Compare characters from both ends of the string and move inward.
        # The goal is to find the smallest index where the character from
        # the left matches the corresponding character from the right.
        # As soon as a match is found, return the index because any future
        # match would have a larger index. If no match is found, return -1.
        #
        # Output:
        # The smallest index i such that s[i] == s[n - i - 1];
        # otherwise, return -1.

        # Brute Force
        # n = len(s)
        # for i in range(n):
        #     if s[i] == s[n - i - 1]:
        #         return i
        # return -1

        # Two Pointers:
        # Use two pointers starting at both ends of the string.
        # Compare the characters and move both pointers inward
        # until a matching pair is found.
        left, right = 0, len(s) - 1

        while left <= right:
            if s[left] == s[right]:
                return left

            left += 1
            right -= 1

        return -1