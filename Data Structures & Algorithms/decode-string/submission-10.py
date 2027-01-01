class Solution:
    def decodeString(self, s: str) -> str:
        result = []

        for i in range(len(s)):

            if s[i] == ']':
                string = ''
                while result and result[-1] != '[':
                    string = result.pop() + string
                result.pop()
                operator = ''

                while result and result[-1].isdigit():
                    operator = result.pop() + operator
                
                result.append(int(operator) * string)
            else:
                result.append(s[i])
        return ''.join(result)