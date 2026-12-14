class Solution:
    def beautifulSubsets(self, nums: List[int], k: int) -> int:
        '''
        Approach:
        Backtrack to create all subsets 
        Helper function to determine if all pairs of elements in subset have an absolute difference of k 
            if so then invalid
            else valid 
        '''            

        #create all subsets
        subsets = [] 
        curr = []

        def dfs(i):
            if i == len(nums):
                subsets.append(curr[:])
                return 
            
            curr.append(nums[i])
            dfs(i + 1)
            curr.pop()
            dfs(i + 1)


        dfs(0)

        count = 0 
        #verify that pairs of elements do not have an absolute difference of k 
        '''

        [2, 2, 4]

        [2, 2, 4]
        [2,2]
        [2,4]
        [2]
        [2,4]
        [2]
        [4]
        []
        '''
        for subset in subsets:
            set_nums = set(subset)
            beautiful = True

            for num in subset:
                if num - k in set_nums or num + k in set_nums:
                    beautiful = False 

            if beautiful:
                count += 1        
            
        return count - 1


