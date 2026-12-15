class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left, right, maxFreq = 0, 0, 0
        freq = [0] * 26
        result = 0


        while right < len(s):
            freq[ord('A') - ord(s[right])] +=1
            maxFreq = max(maxFreq, freq[ord('A') - ord(s[right])])

            while ((right - left + 1) - maxFreq) > k:
                freq[ord('A') - ord(s[left])] -=1
                left +=1
            
            result = max(result, (right - left + 1))
            right +=1
        
        return result