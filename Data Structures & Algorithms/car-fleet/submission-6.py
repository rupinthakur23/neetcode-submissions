class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleet = sorted([[pos, spd] for pos, spd in zip(position, speed)], reverse = True)
        stack = []

        for pos, spe in fleet:
            time = (target - pos) / spe
            stack.append(time)
            while stack and len(stack) > 1 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)
