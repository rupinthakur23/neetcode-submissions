class Solution:
    def minWindow(self, s: str, t: str) -> str:
        sMap, tMap = defaultdict(int), defaultdict(int),
        left, right = 0, 0
        result, window = float('inf'), [0, 0]
        for char in t:
            tMap[char] +=1
        have , keen = len(tMap), 0

        
        for right in range(len(s)):
            sMap[s[right]] +=1

            if s[right] in tMap and sMap[s[right]] == tMap[s[right]]:
                keen +=1
            
            while have == keen:
                if (right - left + 1) < result:
                    result = min(result, right - left + 1)
                    window = [left, right]
                sMap[s[left]] -=1
                if s[left] in tMap and sMap[s[left]] < tMap[s[left]]:
                    keen -=1

                left +=1
        
        left, right = window
        return '' if result == float('inf') else s[left:right + 1]
        
            
        