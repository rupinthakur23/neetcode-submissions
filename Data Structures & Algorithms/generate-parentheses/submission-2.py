class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        resultSet, currSet = [], []

        def backtracking(openN, closeN):
            if openN == closeN == n:
                resultSet.append("".join(currSet))
                return
            
            if closeN > openN:
                return
            
            if openN < n:
                currSet.append('(')
                openN +=1
                backtracking(openN, closeN)
                currSet.pop()
                openN -=1

            if closeN < n:
                currSet.append(')')
                closeN +=1
                backtracking(openN, closeN)
                currSet.pop()
                closeN -=1

        backtracking(0, 0)

        return resultSet