class Solution:
    def solve(self,index ,summ , candidates , target , subsets , result ):
        if summ == target:
            result.append(subsets.copy())
            return 
        if index >= len(candidates) or summ > target:
            return
        
        subsets.append(candidates[index])
        self.solve(index , summ + candidates[index] , candidates , target,subsets,result)

        subsets.pop()
        self.solve(index+1 , summ , candidates , target , subsets , result)

    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        subsets = []
        result = []
        self.solve(0,0,candidates , target , subsets , result)
        return result


        