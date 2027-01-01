from collections import defaultdict
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        '''
            Idea:
            There exists redundant edges in the undirected graph st it causes a cycle within the graph determine the redundant
            edges and return the last one that appears in input 

            Constraints:
            We have nodes 1 to n - n nodes where n can be 3 <= n <= 1000
            We have n edges 
            can a node be connected to it self? no
            are there duplicated edges? no
            graph is connected

            Approach:
            1. Start DFS from node 1

            2. Reach the cycle as this is where the redundant edge lies. all of the edges in this cycle are candidates as
            removing any leads to a connected acyclic graph but we need precisely the edge that appears last in the input

            3. Determine the edges in the cycle and return out of DFS as we now have our candidates 
                - the stack stores all nodes visited in the current path but the cycle starts from the index of the revisted
                node to the end of the stack 
                - add consecutive nodes on the stack as edges to a set from both a to b and b to a to account for random dfs
                traversal order 
                eg 4,1 comes from dfs traversal but 1,4 is the edge that exists in the input so we need both 4,1 and 1,4 in our
                set

            4. Starting from the back of edges determine if edges[i] is contained in the set of edges in the cycle if so then 
            return edges[i]

        '''
        #build graph 
        graph = defaultdict(list)
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)
        
        #will be used to store the nodes in our current path and build candidate edges for our redundant edge
        stack = []

        #visited set tells us when we hit a cycle
        visited = set()

        #stores the edges that are in the cycle
        cycle = set()

        def dfs(node, parent):
            #cycle detected a node revisited a node previously in our path that wasn't a direct parent
            if node in visited:
                #obtain nodes in cycle 
                cycle_nodes = stack[stack.index(node):]
                m = len(cycle_nodes)
                #build edges 
                '''
                    cycle_nodes = [1, 2, 3]
                '''
                for i in range(m - 1):
                    cycle.add((cycle_nodes[i], cycle_nodes[i + 1]))
                    cycle.add((cycle_nodes[i + 1], cycle_nodes[i]))

                #build last edge in cycle 
                cycle.add((cycle_nodes[0], cycle_nodes[-1]))
                cycle.add((cycle_nodes[-1], cycle_nodes[0]))

                return True 
            
            visited.add(node)
            stack.append(node)

            for nei in graph[node]:
                if nei != parent and dfs(nei, node):
                    return True

            '''
                A dead-end branch can't contain any part of the cycle, so backtracking removes it. That way, when you slice from the revisited node to the top of the stack, you get only the cycle's nodes. You've got it.
            '''   
            visited.remove(node)
            stack.pop()
            #cycle not found for particular node 
            return False 

        dfs(1, -1)
        #check last edge in edges first to detect the match in cycle - the match is the redundant edge 
        for i in range(len(edges) - 1, -1, -1):
            a, b = edges[i]
            if (a,b) in cycle:
                return edges[i]


        
       
