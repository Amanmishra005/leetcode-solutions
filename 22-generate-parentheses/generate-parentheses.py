class Solution:
    def solve(self , index , openn , closs , brackets ,result):

        if len(brackets) == index:
            result.append("".join(brackets))
            return
        
        if openn < len(brackets)//2:
            brackets[index] = '('
            self.solve(index+1 , openn+1 , closs , brackets , result)
        
        if closs < openn:
            brackets[index] = ')'
            self.solve(index + 1 , openn , closs +1 ,brackets , result)
    
    def generateParenthesis(self, n: int) -> list[str]:
        brackets = [""] * (2*n)
        result = []
        self.solve(0,0,0,brackets , result)
        return result

        