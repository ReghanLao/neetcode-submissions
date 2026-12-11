class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        '''
            Idea:
            return true if the word exists in the grid

            Constraints:
            1 <= len(word) <= 10 
            1 <= len(board), len(board[0]) <= 5 - worst case board is 5x5 

            Approach: 
            1. Run a DFS on all positions in this matrix
            2. Continue recursing along DFS path as long as the char in the path is matching the char in the word we want to match 
            3. if we can match all characters in the word aka we advance i where i is a ptr representing a position in the word aka char we are analyzing to the end then we have found a valid path 
            4. if we can't this path is invalid 
            5. if we are able to find a match in any direction left, right, up, down we have found a match 
        '''
        n = len(board)
        m = len(board[0])
        #'i' represents the point in word we are matching with the point 'position' in the path we are at

        #dfs should return a bool indicating whether or not the word was found in any paths 
        visited = set()

        def dfs(position, i):
            if i >= len(word):
                return True

            r, c = position[0], position[1]

            #we stop recursing - our pos is out of bounds, we have visited this position in our path, curr char in path is not matching word this path is invalid 
            if r < 0 or r >= n or c < 0 or c >= m or (r,c) in visited or word[i] != board[r][c]:
                return False 

            #choose
            visited.add(position)

            #recurse in all possible directions 
            found = dfs((r, c - 1), i + 1) or dfs((r, c + 1), i + 1) or dfs((r + 1, c), i + 1) or dfs((r - 1, c), i + 1)

            #backtrack 
            visited.remove(position)

            return found 


        for i in range(n):
            for j in range(m):
                if dfs((i, j), 0):
                    return True
        
        return False 
