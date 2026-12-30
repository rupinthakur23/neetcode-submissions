class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for i in range(len(asteroids)):
            survived = True
            while stack and stack[-1] >= 0 and asteroids[i] < 0:
                if stack[-1] > abs(asteroids[i]):
                    survived = False
                    break
                elif stack[-1] < abs(asteroids[i]):
                    stack.pop()
                else:
                    stack.pop()
                    survived = False
                    break
            if survived:
                stack.append(asteroids[i])
        return stack
