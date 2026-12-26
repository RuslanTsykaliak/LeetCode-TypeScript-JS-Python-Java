class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        # We need to check numbers from 1 to 100 and flip their state from True to False, and from False to True
        # every time that number is metioned in the given list.
        # Then, we retrun the list with numbers that are True
        on = [False] * 101
        ans = []

        for bulb in bulbs:
            on[bulb] = not on[bulb]
        for i in range(1, len(on)):
            if on[i]:
                ans.append(i)
        return ans