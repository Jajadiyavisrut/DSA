class Solution:
    def countGoodNumbers(self, n: int) -> int:
        mod=10**9+7
        def mypow(n:int,exp:int) -> int:
            if exp==0:
                return 1
            half=mypow(n,exp//2)
            half=(half*half)%mod
            if exp%2==1:
                return (half*n)%mod
            return half
        even = (n + 1) // 2
        odd= n // 2

        return (mypow(5,even)*mypow(4,odd))%mod