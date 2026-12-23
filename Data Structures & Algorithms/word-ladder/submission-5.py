class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        if endWord not in wordList:
            return 0
        wordList.append(beginWord)
        wordDictionary = defaultdict(list)
        queue = deque([beginWord])
        visited = set([beginWord])

        for word in wordList:
            for i in range(len(word)):
                newWord = word[:i] + '*' + word[i + 1:]
                wordDictionary[newWord].append(word)
        attempts = 1

        while queue:
            for _ in range(len(queue)):
                word = queue.popleft()
                if word == endWord:
                    return attempts
            
                for i in range(len(word)):
                    newWord = word[:i] + '*' + word[i + 1:]

                    for wordMatch in wordDictionary[newWord]:
                        if wordMatch not in visited:
                            queue.append(wordMatch)
                            visited.add(wordMatch)
            attempts +=1
        return 0