class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        '''
            Idea:
            Find all starting points st that from this starting point there
            is a path to a Pacific AND Atlantic Cell

            Constraints:
            Can a land cell contain a negative height or a 0 height?
                0 < heights[r][c] < 1000

            How big can our island be dimension wise? 
                1 < r, c < 100

            Are all heights[r][c] non NULL?
                non NULL values 

        
            Approach:
            Initialize a set of Pacific + Atlantic coords for the given grid 
            
            Start a DFS at every single src node and see if the path starting
            at the src node going in all 4 directions can visit BOTH Pacific
            and Atlantic coords (this coord can flow
            to both Pacific and Atlantic)

            Example:
            1
            1

            Pacific = { (0, -1), (1, -1), (-1, 0), (-1, -1) }
            Atlantic = { (2, -1), (2, 0), (2, 1), (1, 1), (0, 1), (-1, 1) }

            Src (0,0) can visit (-1, 0) and it can visit (0, 1) 
            Src (1, 0) can visit (2, 0) and it can visit (1, -1)


        '''
        res = []

        pacific = set()
        atlantic = set()

        n, m = len(heights), len(heights[0])

        #populate pacific set - horizontal 
        for i in range(-1, 0):
            for j in range(-1, m):
                pacific.add((i,j))

        #populate pacific set - vertical  
        for i in range(n):
            pacific.add((i, -1))

        #populate atlantic set - horizontal
        for i in range(-1, m + 1):
            atlantic.add((n, i))
        
        #populate atlantic set - vertical 
        for i in range(-1, n + 1):
            atlantic.add((i, m))

        #r and c denote the current position in the grid, visited represents all the cells we have visited in the curr path, and value is the value of the prev cell we came from 
        def dfs(r, c, visited, value):
            #basecases
            if (r, c) in pacific:
                self.pacific = True
                return 

            if (r, c) in atlantic: 
                self.atlantic = True 
                return 
            
            #invalid case - already visited cell or cannot visit a neighbor with height greater  
            if (r,c) in visited or heights[r][c] > value: 
                return 
            
            visited.add((r,c))

            #explore all four directions 
            directions = [ [0, -1], [0, 1], [1, 0], [-1, 0] ]

            for d in directions: 
                dfs(r + d[0], c + d[1], visited, heights[r][c])

            #at the end dfs calls will have set the flags or will not have the caller will see the flags value and if both are true then valid src node

        #pacific and atlantic flags
        self.pacific = False
        self.atlantic = False

        for r in range(n):
            for c in range(m):
                #prevent revisting already seen cells in a DFS path 
                visited = set()

                dfs(r, c, visited, heights[r][c])

                if self.pacific and self.atlantic: 
                    res.append([r,c])
                
                self.pacific = False 
                self.atlantic = False 
                
        return res