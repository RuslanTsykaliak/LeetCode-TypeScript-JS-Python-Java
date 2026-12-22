class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # We are given a sctring s with characters
        # number k that repsent how many unique characters should be present
        # We should return the number of the minimum deletions of characters
        # To get the string contain unique characters up to the number
        # The process basicaly, will be 
        # finding character
        # how many times unique character occurs
        # compare it to our number of unique characker k
        # and remove unique characte that occur the less 
        # while counting their removal

        # How about first sort all characters? No that would not work because it only gives us order
        # ans we need count of characters
        # Then use hash man [0] * 26, 
        # and then we need to count numbers of occurence
        # and remove the one that occured the least until we have k number

        count = [0] * 26

        for c in s:
            count[ord(c) - ord('a')] += 1
        count.sort()

        return sum(count[:26 -k])
        