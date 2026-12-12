from collections import Counter

class Solution:
    def search(self, nums: list[int], target: int) -> bool:
        dic=Counter(nums)
        if target in dic:
            return True
        else:
            return False