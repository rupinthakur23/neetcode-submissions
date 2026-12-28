class CountSquares:

    def __init__(self):
        self.ptsCount = defaultdict(int)
        self.pts = []

    def add(self, point: List[int]) -> None:
        self.pts.append(point)
        self.ptsCount[tuple(point)] +=1

    def count(self, point: List[int]) -> int:
        result = 0
        px, py = point

        for x, y in self.pts:
            if abs(px - x) != abs(py -y) or px == x or py == y:
                continue
            result += (self.ptsCount[(px,y)] * self.ptsCount[(x,py)])
        
        return result
        
