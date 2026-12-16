class Solution(object):
    def maxDepth(self, s):
        arr=list(s)
        cnt=0
        m=0
        for i in range(len(arr)):
            if arr[i] == '(':
                cnt+=1
            elif arr[i] == ')':
                m=max(m,cnt)
                cnt-=1

        return m
        