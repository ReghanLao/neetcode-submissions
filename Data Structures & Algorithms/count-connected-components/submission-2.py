from collections import defaultdict 
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        '''
            Understanding:
            Determine the number of connected components in undirected graph 

            Constraints:
            Edges empty? Are we looking for number of components or connected components? 
                Not empty so looking for connected components

            Number of nodes? 
                1 to 2000

            Can a node be connected to itself? If so that would be a connected component right?
                Cannot be connected to itself

            Cycles can exist in connected components right?
                Yes

            No repeated edges 

            Valid connections (a and b vals)

            Idea:
            A connected components represents a connected sequence of 
            nodes 

            We can perform a DFS from a potential start of a sequence
            
            If we revist the same node twice which isn't our
            immediate parent in our DFS we return
            
            Or if we finish going through all neighbors which aren't
            our immediate parent we return 

            Count this as a connected component

            We perform this on all potential starts which haven't 
            been explored - shared visited set 

            Example 1:
            n = 5, edges = [[0,1],[1,2],[3,4]]

            dfs(node, parent)
            dfs(0, -1)

            0 -> 1

            dfs(1, 0)

            0 -> 1 -> 2

            dfs(2, 1)

            components = 1

            dfs(1) -> skipped
            dfs(2) -> skipped

            dfs(3, -1)

            3 -> 

            dfs(4, 3)

            3-> 4

            components = 2

            DONE

            n = 3, edges = [[0, 1], [1, 2], [2, 0]]

            0 - 1 - 2 - 0

            cycle here but this counts as one connected component 

            dfs(0)
                dfs(1)
                    dfs(2)
                        cycle detected
                        ret

            components = 1

            TC:
            V since we visit every vertex once 
            E since we can visit every edge at most twice 

            O(V+E)

            Space:
            our visited set holds V vertices 
            we can have V calls on our recursive call stack 

            CORRECTION:
            detecting cycles doesn't matter here. counting connected components is only concerned with the question: 'has this node been visited in the curr path' if so then we don't revist it agian and we visit other neighbor nodes either way we get the same number of components
        '''

        g = defaultdict(list)
        #build undirected graph 
        for a, b in edges:
            g[a].append(b)
            g[b].append(a)
        
        visited = set()
        components = 0 

        #dfs
        def dfs(node, parent):
            #mark node as visited in curr component
            visited.add(node)

            #visit a node's non visited neighbors 
            for nei in g[node]:
                if nei not in visited:
                    dfs(nei, node)
            
            #after done visiting node's neighbors we can return 
            return 
        
        #count components 
        for node in range(n):
            if node not in visited:
                dfs(node, -1)
                components += 1

        return components