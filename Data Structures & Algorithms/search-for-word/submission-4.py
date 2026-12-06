class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        '''
            Constraints:
            Are all characters in the matrix uppercase english chars? No they can be lowercase enlish characters too

            Are any posiitons empty? No

            How big or small can the matrix get dimensions wise? 5 by 5

            Can word be empty? No

            Approach 1:
            Run a DFS graph traversal starting from every cell and exploring all possible neighbors along the DFS path to see if they form the word. 

            If we are done exploring one path as pop off the recursion stack we need to backtrack and remove the char we chosen and remove from visited set.

            If we find the word we can append that word to a list. If we can't the list will be empty and we return false 

            TC:
            We have m * n starting points and each of these starting points can branch a factor of 4 with a path of at most m * n depth. 

            O(mn * 4^(m*n))

            since we also have to build a string worst case of mn len in each call this looks smth more like 

            O(m*n * 4^(m*n) * m*n)

            SC: 
            Since we can't visit cells twice in a dfs path when building the word we need a visited set which can contain n*m elements worst case. The recursion stack will also contain n*m elements worst case

            Approach 2:
            Instead of the maximum depth in each path for our DFS eg

            if we had 

            A B C
            D E F

            our target is AD
            but if our path is AB then C and then after lets say is F

            no point in continuing this path

            Fix 1: Prune the moment the path stops matching word
                if board[r][c] != word[i]: return False

            our path depth gets improved to L instead of RC 

            Also since we are comparing one char at a time now drop the curr string
            
            Fix 2: Track and index instead of building string
                Index i is how many chars we matched so far and word[i] is the next one we need 
            
            We also should return early once we matched the word 

            Fix 3: Stop exploring other paths if we already found a match. If we matched in any recursive call just return 
        '''
        #n is num of rows and m is number of cols
        n = len(board)
        m = len(board[0])

        #share visited state
        visited = set()

        def dfs(row, col, i):
            #we matched every char in word in this path 
            if i == len(word):
                return True
            
            #stop exploring this invalid path reduces our path depth from n*m to L where L is length of word worst case
            if row >= n or row < 0 or col >= m or col < 0 or (row, col) in visited or board[row][col] != word[i]:
                return False
            
            #choose to explore this cell
            visited.add((row, col))

            #visit all possible directions to find a match 
            found = dfs(row, col - 1, i + 1) or dfs(row, col + 1, i + 1) or dfs(row - 1, col, i + 1) or dfs(row + 1, col, i + 1)

            #visited all directions from row, col so backtrack and remove row,col as explored all possibilites from this cell already
            visited.remove((row, col))
            
            return found

        for i in range(n):
            for j in range(m):
                if dfs(i, j, 0):
                    return True
        
        #dfs never returned True so return False at the end 
        return False

        