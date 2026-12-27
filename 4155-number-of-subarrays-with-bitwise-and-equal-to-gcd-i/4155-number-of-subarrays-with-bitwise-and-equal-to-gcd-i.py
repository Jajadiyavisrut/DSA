import math
from collections import defaultdict
from typing import List

class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        aa=0
        p={}

        for x in nums:
            curr=defaultdict(int)

            curr[(x,x)]+=1

            for (a,g), count in p.items():
                curr[(a & x, math.gcd(g,x))]+=count

            for (a,g),count in curr.items():
                if a==g:
                    aa+=count

            p=curr
        return aa