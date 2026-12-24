class Solution:
    def romanToInt(self, s: str) -> int:
        result = 0
        mapSet = {'I':1, 'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}

        for i in range(len(s)):
            if (i + 1) < len(s) and mapSet[s[i]] < mapSet[s[i + 1]]:
                result -= mapSet[s[i]]
            else:
                result += mapSet[s[i]]
        return result
        