from collections import defaultdict 

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        '''
            Idea:
            Given n nodes from 0 to n-1 and we are also given a list of undirected edges we 
            need to determine if the graph formed with these nodes and edges form a valid tree

            What is a valid tree?
            Graph is entirely connected and there are no cycles in the graph 

            Constraints:            
            Does edges[i][0] and edges[i][1] contain valid nodes? Yes - if a node is
            connected it is connected to a valid node 

            Can a node be connected to itself? No - edges[i][0] != edges[i][1] aka no self
            loops

            Can edges contain dups? No
            How many nodes can we have? Can we have no nodes? 1 <= n <= 2000
            How many edges can we have? Can we have no edges? No edges is possible 

            Idea:
            A graph is an invalid tree when it has a cycle or it has disconnected components

            Approach:
            1. Run DFS on a single node lets say 0 since a tree should be one connected component and if it isn't then we know our ans  
            2. In our DFS Each node should be able to reach every other node (we will use a set)
            3. if unable to visit every other node or we encounter a cycle then false

            example:
            0 - 1
            2 - 3

            dfs(0), set = {0, 1} - cannot reach all n nodes thus invalid 

            0 - 1 - 2 - 3 - 1 - dfs(0) encounters a dup which isn't its parent in our recursive path thus invalid 
        '''

        #maps a node to a list of nodes
        graph = defaultdict(list)
        def buildGraph(graph):    
            #build graph first - undirected so a -> b and b -> a
            for a, b in edges:
                graph[a].append(b)
                graph[b].append(a)
        buildGraph(graph)

        def dfs(node, parent):
            if node in visited: 
                return False 
            
            visited.add(node)

            for nei in graph[node]:
                #don't pass parent as neighbor in dfs traversal
                if nei != parent and not dfs(nei, node):
                    return False       

            #initial caller returns True at the end if valid tree 
            return True 
        
    
        visited = set()
        
        #case 1 dfs encounters a cycle - False
        if not dfs(0, -1):
            return False
        #case 2 len(visited) is not n 
        if len(visited) != n:
            return False 
        
        return True