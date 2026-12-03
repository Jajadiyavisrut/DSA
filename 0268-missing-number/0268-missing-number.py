class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)
        for i in range(n):
            exp=n*(n+1)//2
        return (exp-sum(nums))
        