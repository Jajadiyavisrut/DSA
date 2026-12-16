from collections import Counter
class Solution(object):
    def beautySum(self, s):
        n=len(s)
        total=0
        
        for i  in range(n):
            freq=Counter()
            for j in range(i,n):
                
                freq[s[j]] += 1
                total += max(freq.values()) - min(freq.values())
        return total