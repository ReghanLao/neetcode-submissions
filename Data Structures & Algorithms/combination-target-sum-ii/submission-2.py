class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        n = len(candidates)

        def dfs(i, curr, curr_sum):
            if curr_sum == target:
                res.append(curr[:])
                return None 
            
            if curr_sum > target or i > n - 1: 
                return None

            
            #CHOOSE
            curr.append(candidates[i])
            curr_sum += candidates[i]
            dfs(i + 1, curr, curr_sum)

            #backtrack
            val = curr.pop()
            curr_sum -= val

            #recurse with other option aka i + 1 but handle dup condition
            while i + 1 <= n - 1 and candidates[i+1] == candidates[i]:
                i += 1
            
            dfs(i + 1, curr, curr_sum)

            return None

        dfs(0, [], 0)
        return res