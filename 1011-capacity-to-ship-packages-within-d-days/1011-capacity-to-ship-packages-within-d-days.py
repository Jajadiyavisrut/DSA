class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low=max(weights)
        high=sum(weights)
        day=high
        while low<=high:
            mid=(low+high)//2
            cnt=1
            wei=0
            for w in weights:
                
                if wei+w > mid:
                    cnt+=1
                    wei=w
                else:
                    wei+=w




            if cnt<=days:
                day=mid
                high=mid-1
            else:
                low=mid+1
        return day