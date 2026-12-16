class Solution(object):
    def removeOuterParentheses(self, s):
        res = []
        cnt = 0
        
        for ch in s:
            if ch == "(":
                if cnt > 0: 
                    res.append(ch)
                cnt += 1
            else:
                cnt -= 1
                if cnt > 0: 
                    res.append(ch)
                    
        return "".join(res)



#         if not s:
#             return ""
#         arr = list(s)
#         cnt = 0
#         st = 0
#         ind = set()  
        
#         for i in range(len(arr)):
#             if arr[i] == "(":
#                 if cnt == 0:
#                     st = i
#                 cnt += 1
#             else:
#                 if cnt - 1 == 0:
#                     cnt = 0
#                     ind.add(st) 
#                     ind.add(i)
#                 else:
#                     cnt -= 1
                    
#         string = ""
#         for i in range(len(arr)): 
#             if i not in ind:
#                 string += arr[i]
                
#         return string
