class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        # Input: two strings
        # Process:
        # All characters in the both strings can be replaced without breaking character pattern
        # example "abc" has pattern of 3 difference letters, so "xyz" will return true, and "wtw" will return false as one letter is present 2 times which is breaking a patter of 3 unique letters
        # We can use two hash tables to write combinations of strings s and t
        # using zip to make key:value pairs between s and t
        # example s "abc" and t "xyz" will return two has tables
        # hash_s == {a:z, b:y, c:z}
        # hash_t == {x:a, y:b, z:c}
        # Lastly we need just compare their key:valu pairs:
        # hash_s["a"] will have value "x"
        # hash_t["x"] will have value "a"
        # if someting else != return False
        # Output: boolean True or False

        hash_s, hash_t = {}, {}

        for letter_s, letter_t in zip(s, t):
            if letter_s in hash_s and hash_s[letter_s] != letter_t:
                return False

            if letter_t in hash_t and hash_t[letter_t] != letter_s:
                return False

            hash_s[letter_s] = letter_t
            hash_t[letter_t] = letter_s

        return True
