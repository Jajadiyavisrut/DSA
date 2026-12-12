from collections import Counter

class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        dic=Counter(nums)
        for num,count in dic.items():
            if count==1:
                return num 
