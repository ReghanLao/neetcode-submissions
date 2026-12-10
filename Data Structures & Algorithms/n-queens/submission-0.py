class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        '''
            Idea:
            Find all possible ways to arrange n queens on board st no queens are 
                1. vertical 
                2. horizontal 
                3. diagonal 

            If we place one queen in row x and col y we cannot place another in row x or col y 
            Account for diagonal rules too 

            Backtrack to find all ways using n queens 
                Place at (x,y) recurse undo recurse 
 

            Constraints:
            Can we have n == 0? no
            1 <= n <= 8
        '''
        #populate valid configs using dfs
        # n = 4, configs = [
        #     [(0,1), (1, 3), (2, 0), (3,2)],
        #     [(0, 2), (1, 0), (2, 3), (3, 1)]
        # ]
        configs = []

        #cannot visit same cols, dia, and anti dia
        cols, dia, anti = set(), set(), set()

        curr = []

        def dfs(r):
            if r == n:
                configs.append(curr[:])
                return 
            
            for c in range(n):
                if c in cols or (r - c) in dia or (r + c) in anti:
                    continue 
                
                curr.append((r, c))
                cols.add(c)
                dia.add(r-c)
                anti.add(r+c)

                dfs(r + 1)

                #backtrack 
                curr.pop()
                cols.remove(c)
                dia.remove(r-c)
                anti.remove(r+c)

        dfs(0)

        #for every config in config create a board and populate it 
        boards = []

        for config in configs: 
            #builds grid
            grid = []
            for i in range(n):
                grid.append(n * ['.'])

            #populates grid for current config
            for entry in config:
                r, c = entry[0], entry[1]
                grid[r][c] = "Q"
            
            #transforms grid into acceptable format
            transformed = []
            for row in grid:
                transformed.append("".join(row))
            boards.append(transformed)
            

        return boards
