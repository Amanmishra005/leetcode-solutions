class Solution:
    def solve(self , num , summ , k , n,result,subsets):
        if len(subsets) == k:
            if summ == n:
                result.append(subsets.copy())
            return 
        if num > 9 or summ > n:
            return
        subsets.append(num)
        self.solve(num+1 , summ+num , k , n , result , subsets)
        subsets.pop()
        self.solve(num+1, summ , k , n , result , subsets)
        
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        result = []
        subsets = []
        self.solve(1,0, k , n , result , subsets)
        return result

        