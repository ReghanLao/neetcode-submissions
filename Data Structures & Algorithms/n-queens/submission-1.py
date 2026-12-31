class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        '''
            Idea:
            Return all the possible configurations in which we can place n queens on an n by n chessboard st no
            queens can attack each other

            Constraints:
            what are the bounds of n? 1 <= n <= 8
            returning a list of boards where board[i][j] is a Q or .

            Approach:
            try all possible queen configurations and store valid configurations in a result list we will use
            result list to build output boards 

            1. maintain a set that contains used rows
            2. maintain a set that contains used cols 
            3. maintain a set that contains used diagonals 
            4. maintain a set that contains used anti diagonals 

            choose a coordinate (r,c) and store in candidate list once candidate list reaches n we have a valid 
            configuration to place n configs on the nxn board 

            then backtrack to try another position  

            build output boards using candidate lists stored in result list

            FIX:
            BY FIXING ROWS. When you return to a parent call, its r is unchanged and the for c loop just moves on to the next
            column. It never goes back to earlier columns, and it never switches rows, so no board gets built twice.
        '''

        #contains lists of coordinates eg [ [ (0, 1), (1, 3), (2, 0), (3, 2) ], [ ... ] ]
        res = []

        def backtrack(r, curr, cols, dias, antis):
            #successfully placed n queens on board
            if r == n:
                res.append(curr[:])
                return 
            
            for c in range(n):
                if c not in cols and (r-c) not in dias and (r+c) not in antis:
                    cols.add(c)
                    dias.add(r-c)
                    antis.add(r + c)
                    curr.append((r,c))

                    backtrack(r + 1, curr, cols, dias, antis)

                    curr.pop()
                
                    cols.remove(c)
                    dias.remove(r-c)
                    antis.remove(r+c)

        backtrack(0, [], set(), set(), set())
        
        #build output boards from res list
        output = []
        for config in res:
            row = []
            #n = 4, row = [., ., ., .]
            for i in range(n):
                row.append(".")

            board = []

            #build board
            for i in range(n):
                board.append(row[:])
    
            for r, c in config:
                board[r][c] = "Q"

            cleaned_board = []
            for r in board:
                cleaned = "".join(r)
                cleaned_board.append(cleaned)
            

            output.append(cleaned_board)        

        return output 

