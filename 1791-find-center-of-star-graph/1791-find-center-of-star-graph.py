class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # The most logic is to find one element that present in all sub arrays.

        common = set(edges[0])

        for edge in edges[1:]:
            common &= set(edge)
        
        return common.pop()

