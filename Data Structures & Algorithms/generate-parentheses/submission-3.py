class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        resultList, currList = [], []

        def backtracking(openN, closeN):
            if openN == closeN == n:
                resultList.append(''.join(currList))
                return
                
            if closeN > openN:
                return
            
            if openN < n:
                currList.append('(')
                backtracking(openN + 1, closeN)
                currList.pop()

            if closeN < n:
                currList.append(')')
                backtracking( openN , closeN + 1)
                currList.pop()
        

        backtracking(0,0)
        return resultList

        






        