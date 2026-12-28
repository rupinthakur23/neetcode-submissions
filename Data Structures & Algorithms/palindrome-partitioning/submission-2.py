class Solution:
    def partition(self, s: str) -> List[List[str]]:
        resultList, currList = [], []

        def backtracking(i):
            if i == len(s):
                resultList.append(currList.copy())
                return
            
            for j in range(i, len(s)):
                if self.palindrome(i, j, s):
                    currList.append(s[i:j + 1])
                    backtracking(j + 1)
                    currList.pop()

        backtracking(0)
        return resultList

    def palindrome(self, i, j, s):
        while i < j:
            if s[i] != s[j]:
                return False
            i +=1
            j -=1
        return True
        