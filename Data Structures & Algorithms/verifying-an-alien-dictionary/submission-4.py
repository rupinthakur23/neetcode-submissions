class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        dictionaryMap = defaultdict(str)

        for idx, char in enumerate(order):
            dictionaryMap[char] = idx
        
        for i in range(1, len(words)):
            word1, word2 = words[i - 1], words[i]

            for j in range(len(word1)):
                if j >= len(word2):
                    return False
                if word1[j] != word2[j]:
                    if dictionaryMap[word1[j]] > dictionaryMap[word2[j]]:
                        return False

                    break
        return True
