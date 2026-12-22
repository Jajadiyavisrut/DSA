class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result=[]

        def backtrack(index,path,rem):
            if rem == 0:
                result.append(path[:])
                return
            if index >= len(candidates) or rem < 0:
                return
            path.append(candidates[index])
            backtrack(index,path,rem-candidates[index])
            path.pop()

            backtrack(index+1,path,rem)
        backtrack(0,[],target)
        return result