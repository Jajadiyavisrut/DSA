import bisect
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        
        
        left=bisect.bisect_left(nums,target)
        if left == len(nums) or nums[left] != target:
            return [-1, -1]
        right=bisect.bisect_right(nums,target)
        return left,right-1