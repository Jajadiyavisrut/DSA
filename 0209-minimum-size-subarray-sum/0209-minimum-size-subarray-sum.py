class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        n=len(nums)
        left=0
        total=0
        ans=n+1

        for right in range(n):
            total+=nums[right]

            while total >= target:
                ans=min(ans,right-left+1)
                total-=nums[left]
                left+=1
        if ans == (n+1):
            return 0
        else:
            return ans