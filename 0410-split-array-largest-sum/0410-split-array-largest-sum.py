import math
class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        def split(s:int) -> bool:
            subarray=1
            c_sum=0
            for num in nums:
                if c_sum + num >s:
                    subarray+=1
                    c_sum=num
                else:
                    c_sum+=num
            return subarray <= k

        low=max(nums)
        high=sum(nums)
        while low<high:
            mid=(low+high)//2
            if split(mid):
                high=mid
            else:
                low=mid+1
        return low

        