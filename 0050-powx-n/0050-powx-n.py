class Solution:
    def myPow(self, x: float, n: int) -> float:
        def help(base:float,exp:int) -> float:
            if exp == 0:
                return 1.0
            half=help(base,exp//2)
            if exp%2==0:
                return half*half
            else:
                return  half*half*base

        ans = help(x, abs(n))
        return ans if n >= 0 else 1 / ans