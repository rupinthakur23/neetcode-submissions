class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        len1, len2 = 0, 0
        result = []

        while len1 < len(word1) or len2 < len(word2):
            if len1 < len(word1):
                result.append(word1[len1])
                len1 +=1
            
            if len2 < len(word2):
                result.append(word2[len2])
                len2 +=1
        
        return ''.join(result)

