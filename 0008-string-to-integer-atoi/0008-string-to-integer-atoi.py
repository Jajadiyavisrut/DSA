class Solution(object):
    def myAtoi(self, s):
        s=s.strip()
        num=0
        t=1
        for i in range(len(s)):
            if (s[i]=='+' or s[i]=='-') and i==0 :
                if s[i] == '-':
                   t = -1
            
            elif s[i].isdigit():
                num=num*10+int(s[i])
            else:
                break
        ans=t*num
        if -2**31>ans:
            return -2**31
        elif 2**31-1 <ans:
            return 2**31-1
        else:
            return ans

        