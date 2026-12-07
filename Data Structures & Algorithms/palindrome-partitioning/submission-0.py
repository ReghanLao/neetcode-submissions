class Solution:
    def isPali(self, s, l, r):
        while l <= r:
            if s[l] != s[r]:
                return False 
            l += 1
            r -= 1

        return True

    def partition(self, s: str) -> List[List[str]]:
        '''
            Idea: 
            Given a string split that string into a list of substrings where
            every single portion in those substrings are a palindrome 

            eg 

            "aba"

            [ ["a", "b", "a"], ["aba"] ] 

            "a"
            
            [ ["a"] ]

            "xyz"

            [ ["x", "y", "z"] ]

            Constraints:
            len(s) >= 1
            chars in s are lowercase english chars 

            Approach:
            dfs(i) means that the next piece starts at i 
            the for loop tries every single possible ending piece expanding from 1 char to x chars 
            if the string from [i: j + 1] is a palindrome choose it and recurse
            when i reaches the end every character is a palindrome 
            backtrack to try the next possible ending piece 
        '''
        res = []

        def dfs(i, part):
            if i >= len(s):
                res.append(part[:])
                return 

            for j in range(i, len(s)):
                if self.isPali(s, i, j):
                    part.append(s[i:j+1])
                    dfs(j + 1, part)
                    part.pop()

        dfs(0, [])

        return res 