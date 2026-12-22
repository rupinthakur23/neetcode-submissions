class Twitter:

    def __init__(self):
        self.tweetMap = defaultdict(list)
        self.followersMap = defaultdict(set)
        self.time = -1

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append([self.time, tweetId])
        self.time -= 1 

    def getNewsFeed(self, userId: int) -> List[int]:
        self.followersMap[userId].add(userId)
        result, maxHeap = [], []

        for followerId in self.followersMap[userId]:
            index = len(self.tweetMap[followerId]) - 1
            if index >=0:
                time, tweetId = self.tweetMap[followerId][index]
                heapq.heappush(maxHeap, [time, tweetId, followerId,index - 1])
        
        while len(result) < 10 and maxHeap:
            time, tweetId, followerId, index = heapq.heappop(maxHeap)
            result.append(tweetId)
            if index >=0:
                time, tweetId = self.tweetMap[followerId][index]
                heapq.heappush(maxHeap, [time, tweetId, followerId, index - 1])

        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followersMap[followerId].add(followeeId)
        
    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followersMap[followerId]:
            self.followersMap[followerId].remove(followeeId)
        
