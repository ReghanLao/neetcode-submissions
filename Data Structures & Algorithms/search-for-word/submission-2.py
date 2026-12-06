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
        '''
        #n is num of rows and m is number of cols
        n = len(board)
        m = len(board[0])

        #will be populated with the word if it is found in dfs traversal 
        res = []

        def dfs(position, curr, visited):
            row, col = position[0], position[1]

            #base case - does curr word == word 
            curr_word = "".join(curr)
            
            if curr_word == word:
                res.append(curr_word)
                return 

            #visit neighbors 
            directions = [ [0, -1], [0, 1], [1, 0], [-1, 0] ]

            for d in directions:
                new_row = d[0]
                new_col = d[1]

                if (0 <= row + new_row < n) and (0 <= col + new_col < m) and (row + new_row, col + new_col) not in visited:
                    #choose
                    visited.add((row + new_row, col + new_col))
                    curr.append(board[row + new_row][col + new_col])

                    #recurse
                    dfs((row + new_row, col + new_col), curr, visited)

                    #backtrack 
                    visited.remove((row + new_row, col + new_col))
                    curr.pop()


        #for every element
        for i in range(n):
            for j in range(m):
                dfs((i, j), [board[i][j]], {(i,j)})

        return len(res) > 0 