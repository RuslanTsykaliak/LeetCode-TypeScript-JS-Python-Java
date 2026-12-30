class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        # Maping is the best approach
        # we will need to build a map of unique strings
        # then return a string in the position k
        #
        # However, what will be a brute force approach?
        # we need to return a distinct string (unique)
        # and in the k position
        # so if we will be checking every element in an array
        # we need to confirm if it is unique
        # if it is dublicate we can stop on the first duplicate
        # then what position it is compare to other unique string?
        # we need at the position k, so we can start using counter
        # when first uniqu eleme is found count += 1
        # and when count == k we can return that string
        # else we just return ""

        n = len(arr)
        count = 0

        for i in range(n):
            is_unique = True

            for j in range(n):
                if i != j and arr[i] == arr[j]:
                    is_unique = False
                    break

            if is_unique:
                count += 1

                if count == k:
                    return arr[i]
        return ""
