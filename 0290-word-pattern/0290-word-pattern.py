class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        # Input: two strings, one contained letters and another words separated by empty space
        # Process:
        # we need to map (hash) single letter from pattern to a single word from s
        # the catch is that the same letter cannot map to differnt words 
        # and the differed words cannot map to the same letter
        # We can use hash map and check key:value
        # Output: boolean True or False

        hash_char, hash_word = {}, {}

        if len(pattern) != len(s.split()):
            return False

        for char, word in zip(pattern, s.split()):

            if char in hash_char and hash_char[char] != word:
                return False

            if word in hash_word and hash_word[word] != char:
                return False

            hash_char[char] = word
            hash_word[word] = char
        
        return True