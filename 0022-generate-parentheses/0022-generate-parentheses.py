class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        stack=[]
        res=[]
        def stk(op,cl):
            if op==cl==n:
                res.append("".join(stack))
                return
            if op < n:
                stack.append("(")
                stk(op+1,cl)
                stack.pop()
            if cl < op:
                stack.append(")")
                stk(op,cl+1)
                stack.pop()
        stk(0,0)
        return res