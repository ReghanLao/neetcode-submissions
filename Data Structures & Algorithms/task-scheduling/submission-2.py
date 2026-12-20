from collections import Counter, deque 
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        '''
            Idea:
            We can pull tasks from the list of tasks and we want to determine the minimum number of CPU
            cycles required to finish all tasks while ensuring that identical tasks have a seperation of n
            cycles between them 

            Constraints:
            tasks[i] -> uppercase eng char 
            len of tasks? between 1 and 100
            bounds for n? no seperation for identical tasks? between 0 and 100 

            example 

            tasks = A, A, A, B, C, n = 3

            A -> B -> C -> idle -> A -> idle -> idle -> idle -> A 
            9 cycles used

            A used at cycle 0 avail after cycle 3 
            B used at cycle 1 avail after cycle 4
            C used at cycle 2 avail after cycle 5
            
            A used at cycle 4 avail after cycle 7

            alternate selection 

            B -> C -> A -> idle -> idle -> idle -> A -> idle -> idle -> idle -> A
            11 cycles 

            alternate selection

            B -> A -> C -> idle -> idle -> A -> idle -> idle -> idle -> A 
            10 cycles 

            tasks = A, A, C, n = 2

            A -> C -> idle -> A
            4 cycles 

            C -> A -> idle -> idle -> A
            5 cycles

            From our examples to reduce the number of cycles required we want to choose process the most 
            frequently occuring task first since processing the a lower occuring task first will require us 
            to place more cooldowns between the more frequently occuring tasks 

            Approach:
            1. Use a heap to keep track of which task to process next (organized by qty left to process)
            2. When processing a task keep track of when it is going to be available next 
            3. We can use a PQ to store tasks and when they are going to be next available since recently 
            processed tasks will always appear at the front ready to be processed next 
        '''

        counts = Counter(tasks)
        heap = []
        q = deque()

        for _, qty in counts.items():
            heapq.heappush_max(heap, qty)
        
        #process tasks and keep track of cycles 

        cycles = 0


        #while we have tasks remaining in our heap to process or tasks to eventually process in our PQ 
        while heap or q:
            #whether we process a task or idle a cycle is used to account for either 
            cycles += 1

            #process the most occuring tasks first
            #processing means removing from the heap and calculating when the task will be next available if its count is now still greater than 0 - TLDR we should remove from the heap permantly if its count is 0 basically
            if heap:
                count = heapq.heappop_max(heap)

                if count - 1 > 0: 
                    #the pq should know when this task can be re added to heap to be processed and how many qtys left of this task we have so the heap knows this when it processes it 
                    q.append((cycles + n, count - 1))

            #there is a task which is ready to be processed 
            #eg A was processed at cycle 0 now its cycle 3 so we load it back into the heap to be processed in cycle 4
            if q and q[0][0] == cycles:
                _, count = q.popleft()

                heapq.heappush_max(heap, count)
                

        return cycles 


        