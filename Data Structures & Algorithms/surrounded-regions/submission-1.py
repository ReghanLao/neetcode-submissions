from collections import deque 

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        '''
            Idea:
            For every region of Os that are surrounded 4 directionally by Xs replace those Os with Xs 

            Constraints:
            board[i] can only be O or X right? any null nodes in our board? only O or X and no null nodes
            dimensions of board? 1 <= n,m <= 200
            can our board only contain all Os or only contain all Xs? yes

            X X X O     
            X O O X
            X O O X
            X X O X

            Observation 1:
            if we do a BFS traversal from one of the inner Os we can reach outer O thus this entire region
            is not surrounded

            X X X O     
            X O O X
            X O O X
            X X X X

            Observation 2:
            if we do a BFS traversla from one of the inner 0s we cannot reach any outer O thus this entire
            region is surrounded

            Generalization:

            Regions are 4 directionally surrounded if they are not connected to any O cells that are on the 
            edge of the grid 

            Approach 1: 
            We can run a BFS from every O cells and continue to traverse O cells but if we land in an edge
            cell then this sequence of O cells that we visited cannot be surrounded therefore cannot be
            captured so we return False else return True 

            The cells that we accumulated in from our BFS traversla in our set if BFS returns true will be
            replaced with Xs

            TC: O((n*m)^2)

            Better Approach (similar to Pacific Atlantic Prob):
            Investigate all edge Os and determine which Os can reach this one using DFS
            This will only have us visit worst case n*m Os 
            Exclude these cells (the edge Os and the ones reached by edge Os)
            Then fill grid when grid[r][c] == O and not in the excluded set 
        '''

        edge = set()

        n, m = len(board), len(board[0])
        
        #retrieves the edge cells in which are Os - less than n*m time thus O(n*m)
        def getEdges(edge):
            #top edge
            for i in range(m):
                if board[0][i] == "O":
                    edge.add((0, i))
            #bot edge 
            for i in range(m):
                if board[n - 1][i] == "O":
                    edge.add((n - 1, i))
            #left edge 
            for i in range(n):
                if board[i][0] == "O":
                    edge.add((i, 0))
            #right edge 
            for i in range(n):
                if board[i][m - 1] == "O":
                    edge.add((i, m - 1))

        getEdges(edge)
        
        exclude = set()

        #include edge Os in exclude set too 
        for e in edge:
            exclude.add(e)

        directions = [
            [-1, 0],
            [1, 0],
            [0, -1],
            [0, 1]
        ]

        def dfs(r, c, visited):
            if r >= n or r < 0 or c >= m or c < 0 or (r,c) in visited or board[r][c] != "O":
                return 
            
            #this is an O cell we need to mark as visited and since its reachable from the edge we need to exclude it 
            visited.add((r,c))
            exclude.add((r,c))

            for d in directions:
                dfs(r + d[0], c + d[1], visited)

        #don't revist the same Os cells 
        visited = set()

        #iterate through all edge Os and determine which cells to exclude
        for e in edge:
            r, c = e

            dfs(r, c, visited)
        
        #fill all O cells as X that are not excluded

        for r in range(n):
            for c in range(m):
                if board[r][c] == "O" and (r, c) not in exclude:
                    board[r][c] = "X"

        