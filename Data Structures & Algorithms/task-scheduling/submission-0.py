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
            We associate a count with every task - start the task with the largest count first as this minimizes the idle time later

            Approach:
            1. Store task counts on a max heap so we are able to priortize tasks with largest count
            2. use a queue to remember when a used task will be available next
                when we pop from the heap update its next remaining count and next availibility on the queue - earlier entries will the 'next available' 
            3. if no tasks are available account for this as idle time 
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

            if heap:
                val = heapq.heappop_max(heap) - 1

                if val > 0:
                    #this task will be available at time + n time later 
                    avail = time + n 

                    q.append((val, avail))

            
            #if there is smth on the queue and its an available task then we process it 
            if q and q[0][1] == time:
                val = q.popleft()[0]
        
                heapq.heappush_max(heap, val)

        
        return time 
