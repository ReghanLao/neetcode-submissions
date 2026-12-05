class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        '''
            A trick to help us visualize how duplicate subsets are created is sorting the input. 

            Since [1,2] and [2,1] are the same we can sort the array without affecting the corretness of the answer 

            We see that if we anchor a branch at [1] and then later on in another branch do the same we get duplicate subsets so while the curr num == the next num to process skip it to skip producing dup subsets
        '''
        nums.sort()
        res = []

        def dfs(i, cand):
            if i > len(nums) - 1:
                res.append(cand[:])
                return None
            
            #take element 
            cand.append(nums[i])
            dfs(i + 1, cand)

            #backtrack
            cand.pop()

            #check for dup subset condition
            while i + 1 <= len(nums) - 1 and nums[i + 1] == nums[i]:
                i += 1
            
            #safe to recurse since no dups will now be produced
            dfs(i + 1, cand)

            return None


        dfs(0, [])

        return res