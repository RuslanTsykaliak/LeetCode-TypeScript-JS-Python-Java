class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for letter in s:
            if stack and abs(ord(stack[-1]) - ord(letter)) in (1, 25):
                stack.pop()
            else:
                stack.append(letter)
        
        return "".join(stack)