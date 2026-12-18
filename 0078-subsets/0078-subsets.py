class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        arr = []
        subset = []

        def backtrack(i):
            if i == len(nums):
                arr.append(subset[:]) 
                return

            subset.append(nums[i])
            backtrack(i + 1)

            subset.pop()
            backtrack(i + 1)

        backtrack(0)
        return arr
