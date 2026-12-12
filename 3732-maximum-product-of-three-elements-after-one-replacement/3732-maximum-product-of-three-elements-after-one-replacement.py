class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # if 0 in nums:
        #     l=nums.index(0)
        # else:
        #     l=nums.index(min(nums))

        # ans=1
        # minus=0
        # for i in range(len(nums)):
        #     if i!= l:
        #         ans=ans*nums[i]
        # if ans<0:
        #     ans=ans*(10**5)*-1
        # else:
        #     ans=ans*(10**5)

        # return ans


        nums.sort(key=abs)

        return abs(nums[-1]*nums[-2]*(10**5))
