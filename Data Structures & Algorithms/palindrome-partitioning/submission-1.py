class Solution:
    def isPali(self, i, j, s):
        while i <= j:
            if s[i] != s[j]:
                return False 
            i += 1
            j -= 1
        return True
    def partition(self, s: str) -> List[List[str]]:
        '''

                        "aab"
                    a    aa   aab
                  a  ab
                b 

        a | a | b -> each substring is a palindrome
            a | ab -> not every substring is a palindrome
        aa | b -> each substring is a palindrome
        aab -> not every substring is a palindrome

        Idea:
        Idenitify all possible splits and determine if each split is a palindrome

        Approach:
        Backtrack to create splits
        Verify that split is a palindrome if so then recurse and explore next possible split
        After verifying backtrack and explore other splits
        '''
        res = []

        #i is start the of the current split and curr holds the list of valid splits st that splits are palindromes 
        def dfs(i, curr):
            #we have verified the current collection of splits (using all chars) to be all palindromes 
            if i >= len(s):
                res.append(curr[:])
                return 
            
            #verify part at i to j 

            for j in range(i, len(s)):
                if self.isPali(i, j, s):
                    curr.append(s[i:j + 1])

                    dfs(j + 1, curr)

                    curr.pop()

        dfs(0, [])

        return res