class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        minHeap = []
        charMap = {'a':a, 'b':b, 'c':c}

        for key, val in charMap.items():
            if val > 0:
                minHeap.append([-val, key])
        heapq.heapify(minHeap)
        prev = None

        result = []

        while minHeap:
            cnt, char = heapq.heappop(minHeap)

            if len(result) >1 and result[-1] == result[-2] == char:
                if not minHeap:
                    return ''.join(result)
                
                prev = [cnt, char]
            else:
                result.append(char)
                cnt +=1
                if cnt:
                    heapq.heappush(minHeap, [cnt, char])
                
                if prev:
                    heapq.heappush(minHeap, prev)
                prev = None
        return ''.join(result)


        