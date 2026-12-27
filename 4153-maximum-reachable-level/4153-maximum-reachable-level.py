class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:    
        while x<100:
            rate=fastRate if x < 70 else slowRate
            if t>= rate:
                t-=rate
                x+=1
            else:
                break
        return x