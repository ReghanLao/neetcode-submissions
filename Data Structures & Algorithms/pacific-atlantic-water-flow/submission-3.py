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

        
            Brute Force Approach (n*m)^2:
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

            Optimization (reverse DFS) - n*m:
            Instead of having each cell solve previously answered subproblems (each cell running its own dfs) we can have the cells that can directly reach the oceans run DFS
            
            1. run DFS starting from pacific nodes
            2. run DFS starting from the atlantic nodes
            3. identify the overlap these nodes can visit both the pacific and atlantic 

            each of these only take n*m time so our overall TC is n*m 

        '''
        def dfs(visited, r, c, prev_height):
            #base case - out of bounds or invalid height (curr height is greater than next height) or already visited
            if r >= n or r < 0 or c >= m or c < 0 or (r,c) in visited or prev_height > heights[r][c]:
                return 
            
            visited.add((r,c))

            directions = [ [0, -1], [0, 1], [-1, 0], [1, 0] ]

            for d in directions:
                dfs(visited, r + d[0], c + d[1], heights[r][c])

        n, m = len(heights), len(heights[0])

        #dfs starting from pacific nodes
        pacific_visited = set()
        #goes from (0, 0) to (0, m - 1) horizontally - visits at most n*m cells
        for i in range(m):
            dfs(pacific_visited, 0, i, heights[0][i])
        #goes from (0. 0) to (n - 1, 0) vertically - visits at most n*m cells
        for i in range(n):
            dfs(pacific_visited, i, 0, heights[i][0])

        #dfs starting from atlantic nodes
        atlantic_visited = set()
        #goes from (n - 1, 0) to (n - 1, m - 1) horizontally - visits at most n*m cells
        for i in range(m):
            dfs(atlantic_visited, n - 1, i, heights[n-1][i])
        #goes from (0, m - 1) to (n - 1, m - 1) vertically - visits at most n*m cells
        for i in range(n):
            dfs(atlantic_visited, i, m - 1, heights[i][m-1])


        res = []

        # find the overlap 
        for r in range(n):
            for c in range(m):
                if (r,c) in pacific_visited and (r,c) in atlantic_visited:
                    res.append([r,c])

        return res