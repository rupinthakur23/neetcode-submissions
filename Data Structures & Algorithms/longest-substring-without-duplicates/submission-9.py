class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        uniqueCharacters = set()
        left, right, result = 0, 0, 0

        while right < len(s):
            if s[right] not in uniqueCharacters:
                uniqueCharacters.add(s[right])
            else:
                while s[right] in uniqueCharacters:
                   uniqueCharacters.remove(s[left])
                   left +=1
                uniqueCharacters.add(s[right])
            result = max(result, right - left + 1)
            right +=1
        return result