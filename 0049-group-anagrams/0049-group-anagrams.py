class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # Input: a list of strings
        # Process:
        # First, we need to find anagrams, inside of the list
        # Second, we need to group them together
        # Output: a list of list of strings that are anagrams (have the same letters)

        result = defaultdict(list)

        for word in strs:
            count = [0] * 26

            for letter in word:
                count[ord(letter) - ord('a')] += 1

            result[tuple(count)].append(word)
        
        return list(result.values())

