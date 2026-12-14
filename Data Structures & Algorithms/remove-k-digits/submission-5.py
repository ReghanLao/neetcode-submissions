from collections import deque
class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        #remove greatest digits to the left 
        #if inc. number is smaller than number on stack pop - pop only k times 

        stack = deque()
        count = 0 

        for n in num: 
            while stack and int(n) < int(stack[-1]) and count < k:
                stack.pop()
                count += 1

            stack.append(n)

        while stack and stack[0] == '0':
            stack.popleft()

        #if the number of pops that remain are less than k pop left most elements 
        while stack and count < k:
            stack.pop()
            count += 1

        res = "".join(stack)

        if res == "":
            return "0"
        return res

