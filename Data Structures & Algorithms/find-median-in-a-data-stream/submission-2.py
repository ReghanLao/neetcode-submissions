import heapq
'''
    Idea:
    Find the median in a growing stream of integers 

    Constraints:
    -100,000 <= num <= 100,000
    how many calls will be made to addNum and findMedian? At most 50,000

    Approach 1: 
    1. maintain a list to store the numbers from the data stream 
    2. Sort the list and identify the median element (for odd thats the middle of list & for even its the avg of the two middle elements)

    TC:
    addNum - O(1)
    findMedian - O(nlogn)

    Approach 2:
    Two Heaps 

    max heap for lower half
    min heap for upper half 

    By having these two heaps represent our stream we are able to efficiently determine our median in O(1)
    time for both the cases of odd number of elements in our stream and even number of elements in our 
    stream 
    
    The invariant that we will be maintaining is that the left half aka our max heap will be equal or have one more element than our right half aka our min heap 

    TC:
    findMedian() -> O(1) just retrieving the top elements from our heap 
    addNum() -> n elements are split between lower and upper and performing an operation on both sums to log n 
    
'''
class MedianFinder:

    def __init__(self):
        # max heap
        self.lower = []
        
        # min heap 
        self.upper = []

        # len of stream
        self.n = 0 

    def addNum(self, num: int) -> None:
        self.n += 1

        # add to lower half and move greatest element to upper half to ensure lower < upper 
        heapq.heappush_max(self.lower, num)

        max_element = heapq.heappop_max(self.lower)

        heapq.heappush(self.upper, max_element)

        # if invariant is broken restore lower half to have one more element 
        if len(self.upper) > len(self.lower):
            min_element = heapq.heappop(self.upper)

            heapq.heappush_max(self.lower, min_element)

    def findMedian(self) -> float:
        if self.n % 2 == 0:
            return ((self.lower[0] + self.upper[0]) / 2)
        
        return self.lower[0]
        