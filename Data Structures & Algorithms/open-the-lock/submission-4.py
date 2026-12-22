class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        deadends = set(deadends)
        if target in deadends or '0000' in deadends:
            return -1
        
        total = 0
        queue = deque()
        queue.append('0000')
        deadends.add('0000') 

        while queue:
            for _ in range(len(queue)):
                lockCode = queue.popleft()
                if lockCode == target:
                    return total
                
                for i in range(4):
                    for j in [1, -1]:
                        newdigit = str((int(lockCode[i]) + j + 10)%10)
                        newLockCode = lockCode[: i] + newdigit + lockCode[ i +1:]
                        if newLockCode in deadends:
                            continue
                        queue.append(newLockCode)
                        deadends.add(newLockCode) 
            total +=1

        return - 1