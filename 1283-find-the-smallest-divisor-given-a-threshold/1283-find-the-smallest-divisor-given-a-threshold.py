import math

class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        
        low=1
        high = max(nums)
        n = high
        while low<=high:
            mid=(low+high)//2
            a=sum(math.ceil(num/mid) for num in nums)
            if a<=threshold:
                n=mid 
                high=mid-1
            else:
                low=mid+1
        return n