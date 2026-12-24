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
        '''

        edge = set()

        n, m = len(board), len(board[0])
        
        def getEdges(edge):
            #top edge
            for i in range(m):
                edge.add((0, i))
            #bot edge 
            for i in range(m):
                edge.add((n - 1, i))
            #left edge 
            for i in range(n):
                edge.add((i, 0))
            #right edge 
            for i in range(n):
                edge.add((i, m - 1))
        getEdges(edge)

        def bfs(visited, r, c):
            #inc. cell is an edge cell immediately false bc not surrounded
            if (r,c) in edge:
                return False

            q = deque()

            visited.add((r, c))
            q.append((r, c))

            directions = [
                [-1, 0],
                [1, 0],
                [0, -1],
                [0, 1]
            ]

            while q: 
                row, col = q.popleft()

                for d in directions: 
                    new_r = row + d[0]
                    new_c = col + d[1]

        

                    if (0 <= new_r < n) and (0 <= new_c < m) and (new_r, new_c) not in visited and board[new_r][new_c] == "O":
                        if (new_r, new_c) not in edge:
                            q.append((new_r, new_c))
                            visited.add((new_r, new_c))
                        else:
                            print('hit')
                            return False 
            
            return True 

            

        #bfs on our O cells 
        for r in range(n):
            for c in range(m):
                if board[r][c] == 'O':
                    visited = set()

                    #if our region is surrounded then we fill the cells in visited
                    if bfs(visited, r, c):
                        for row, col in visited:
                            board[row][col] = 'X'
        
                    
                

                