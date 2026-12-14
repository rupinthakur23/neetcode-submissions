class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        counterS1, counterS2 = [0] * 26, [0] * 26

        for char in s1:
            counterS1[ord('a') - ord(char)] +=1
        
        left, right = 0, 0

        while right < len(s2):
            counterS2[ord('a') - ord(s2[right])] +=1

            if (right - left + 1) == len(s1):
                if counterS1 == counterS2:
                    return True
                else:
                    counterS2[ord('a') - ord(s2[left])] -=1
                    left +=1
            right +=1
        return False
