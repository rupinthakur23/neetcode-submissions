class Solution:
    def isValid(self, s: str) -> bool:
        bucketMap = {
            '(': ')',
            '{': '}',
            '[':']'
        }

        stack = []

        for char in s:
            if char in bucketMap:
                stack.append(bucketMap[char])
            else:
                if not stack or stack.pop() != char:
                    return False
        
        return True if not stack else False