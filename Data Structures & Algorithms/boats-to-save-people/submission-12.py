class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        result = 0
        left, right = 0, len(people) - 1

        while left < right:
            if people[left] + people[right] > limit:
                right -=1
            else:
                left +=1
                right -=1
            result +=1
        
        return result + 1 if left == right else result