class Solution:
     #determines if the difference in chars between two words (nodes)
    def difference(self, curr, candidate):
        diff = 0    

        #both words are guranteed to be the same len
        for i in range(len(curr)):
            if curr[i] != candidate[i]:
                diff += 1

        return diff 
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0 

        res = 1
        q = deque()
        visited = set()

        q.append(beginWord)
        visited.add(beginWord)

        while q:
            #process one level at a time
            res += 1

            for _ in range(len(q)):
                node = q.popleft()

                #determine all possible valid neighbors 
                for nei in wordList:
                    if nei not in visited and self.difference(node, nei) == 1:
                        if nei == endWord:
                            return res
                            
                        visited.add(nei)
                        q.append(nei)

            
        return 0