class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        letterMap = {
            '2' : 'abc',
            '3' : 'def',
            '4' : 'ghi',
            '5' : 'jkl',
            '6' : 'mno',
            '7' : 'pqrs',
            '8' : 'tuv',
            '9' : 'wxyz',
        }
        result = []
        def backtracking(i, output):
            if i >= len(digits):
                result.append(output)
                return
            
            for j in letterMap[digits[i]]:
                backtracking(i + 1, output + j)
        if digits:
            backtracking(0, '')
        return result