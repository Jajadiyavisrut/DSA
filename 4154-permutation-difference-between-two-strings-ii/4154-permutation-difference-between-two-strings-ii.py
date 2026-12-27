from collections import defaultdict

class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        st=defaultdict(list)
        tt=defaultdict(list)
        for i in range(len(s)):
            st[s[i]].append(i)
            tt[t[i]].append(i)

        ans=0
        for ch in st:
            for i,j in zip(st[ch],tt[ch]):
                ans+=abs(i-j)

        return ans