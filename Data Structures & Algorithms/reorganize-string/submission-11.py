class Solution:
    def reorganizeString(self, s: str) -> str:
        counts = Counter(s)

        minHeap = [[-val, key] for key, val in counts.items()]
        heapq.heapify(minHeap)
        result = []
        lastChar = [None, None]

        while minHeap:
            cnt, char = heapq.heappop(minHeap)
            if char == lastChar[1]:
                return ''
            else:  
                result.append(char)
                cnt +=1
                if lastChar[0]:
                    heapq.heappush(minHeap, lastChar)
                    lastChar = [None, None]
                if cnt < 0:
                    lastChar = [cnt, char]
        
        return ''.join(result) if len(result) == len(s) else ''
