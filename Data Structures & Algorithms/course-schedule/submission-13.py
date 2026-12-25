from collections import defaultdict 

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        '''
            Idea:
            We have a sequence of courses aka a total of numCourses where our courses go from
            course 0 -> course n - 1

            we can take course a if we can take course b 

            a -> b (a depends on b and since b doesn't depend on anything we can take b and we can take a)

            Determine for all sequences if this is possible 

            Some sequences may be independent of each other eg 

            a -> b 
            c -> d

            Constraints:
            every course is an int 0 to inf? 0 to 1000 - 1
            prerequsites is a list of lists containing two ints each? yes
            how big can numCourses be? 1000 is the max 
            prerequsite pairs unqiue? yes

            Idea:
            A course can be taken if it has no outgoing dependencies. If b can be taken and a depends on it
            then a can be taken.

            Approach:
            Use a DFS to traverse the graph components produced by prerequsites if we are able to traverse 
            through all components without entering a loop then we can return true at the end 
        
        '''
        def dfs(node, visited):
            #course has not neighbors thus it can be taken 
            '''
            0 -> 1 
            '''
            if not graph[node]:
                return True 
            
            if node in visited:
                return False 
            
            visited.add(node)

            for nei in graph[node]:
                if not dfs(nei, visited):
                    return False 


            #after visiting 1 backtrack and remove it so other paths can 
            visited.remove(node)

            #cache result 
            graph[node] = []

            #sequence starting at this particular node is valid 
            return True


        graph = defaultdict(list)

        #build the graph as an adj list (map course -> list of prereq)
        for course, pre in prerequisites:
            graph[course].append(pre)
        
        #run a dfs starting from every node in the graph if it can be traverse w/o loops this is a valid sequence 
        for i in range(numCourses):
            visited = set()
            if not dfs(i, visited):
                return False 
        
        #dfs with all starting nodes produce true => all course sequences are valid 
        return True


