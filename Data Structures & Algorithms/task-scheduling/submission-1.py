from collections import Counter, deque
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        '''
            Idea:
            Determine the min number of intervals to finish all tasks where we make sure there is always a gap of n intervals between the same tasks 

            Constraints:
            tasks[i] in {A-Z}
            0 <= n <= 100
            1 <= len(tasks) < 10^4
            
            n == 0 any sequence will give us the min number of ints to finish all tasks 

            Idea:
            Greedily run the ready task with the most copies left, using a max heap, to keep idle time low. Tasks on cooldown wait in a queue and return to the heap when their time is up. If the heap is empty, that tick is idle.
        '''
        counts = Counter(tasks)

        #store a tasks' counts on the max heap - tells us which task to process next and tells us how many of them exist to process
        heap = []

        for _, value in counts.items():
            heapq.heappush_max(heap, value)
        
        #pq will tell us which is the next available task at time x 
        q = deque()

        time = 0

        '''
            n = 3
            heap = [(1)]
            q = [(2, 5)]

            A -> B -> C -> idle -> A

            time = 5

        '''
        #while we have tasks left to process 
        while heap or q:
            time += 1

            #if there are tasks to process process else idle 
            if heap:
                val = heapq.heappop_max(heap) - 1

                if val > 0:
                    #this task will be available at time + n time later 
                    avail = time + n 

                    q.append((val, avail))

            
            #if there is smth on the queue and its an available task then load into heap to be processed next 
            if q and q[0][1] == time:
                val = q.popleft()[0]
        
                heapq.heappush_max(heap, val)

        
        return time 
