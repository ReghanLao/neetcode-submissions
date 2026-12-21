from collections import deque 

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        '''
            Think about reverse graph traversal 

            Traversal from the land nodes using BFS/DFS -> (n*m)^2

            Traversal from the treasure chest nodes simultaneously using a 
            BFS where an expansion of a level indicates that a land node is 
            one closer to that treasure chest -> n*m since we only would have
            to visit n*m nodes once

            Why not DFS from treasure chest nodes? Backtracking a level value
            is more of a hassle than having BFS naturally increment it as it
            expands out one level 
        '''
        n, m = len(grid), len(grid[0])

        #obtain src nodes to run multi source bfs
        src_nodes = set()

        for r in range(n):
            for c in range(m):
                if grid[r][c] == 0:
                    src_nodes.add((r,c))

        #run level order BFS from sources 
        q = deque()
        visited = set()

        #load src nodes into deque and mark visited
        for src in src_nodes:  
            q.append(src)
            visited.add(src)
        
        #BFS

        #directions in which a node can move 
        directions = [ [0, -1], [0, 1], [-1, 0], [1, 0] ] 
        level = 0 

        while q: 
            #process nodes in the current level 
            for _ in range(len(q)):
                r, c = q.popleft()
                #check if node is a land cell if so its distance to treasure is level
                if grid[r][c] == 2147483647:
                    grid[r][c] = level 

                #append the node's neighbors to be processed in the next level IF VALID
                for d in directions:
                    nr = r + d[0]
                    nc = c + d[1]

                    if 0 <= nr < n and 0 <= nc < m and (nr, nc) not in visited and grid[nr][nc] != -1:
                        visited.add((nr,nc))
                        q.append((nr,nc))

            
            level += 1
                
