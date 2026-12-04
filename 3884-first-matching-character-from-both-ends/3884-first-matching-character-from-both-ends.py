class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        # Input: string of lowercase English letter
        # Process: we need to compare the letters from begining and from end to find the same one, the goal is to find the samlles index so once the index is found we can return because there no need to continue checking for bigger indexes, if nothing fount return -1
        # Output: the smallest index i such that s[i] == s[n - i - 1], otherwise, return -1

        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i
        return -1
