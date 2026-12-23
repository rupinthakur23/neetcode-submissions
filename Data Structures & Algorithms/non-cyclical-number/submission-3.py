class Solution:
    def isHappy(self, n: int) -> bool:
        visited = set()

        while n != 1:
            squares = self.calculateSquares(n)
            if squares in visited:
                return False
            visited.add(squares)
            n = squares
        return True

    def calculateSquares(self, n):
        total = 0
        while n > 0 :
            digit = n % 10
            total += (digit * digit)
            n = n //10
        return total
        