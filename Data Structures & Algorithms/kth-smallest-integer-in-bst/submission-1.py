# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        '''
            Idea:
            We want to return the kth smallest node in BST

            Constraints:
            k > 0? yes 
            there has to be at least k nodes in the BST? yes
            can tree be empty? no we must have at least one node

            Approach 1:
            Run an inorder traversal on the BST and store values in an array and
            return the kth smallest - O(n) time and O(n) space 

            Approach 2:
            Iterative inorder traversal its the same idea as recursive inorder traversal but with a stack 
            
            

            k = 3

            4 
        3      5

        stack = [4, 3]
        curr = 3 
        curr = curr.left = None

        process node on stack similar to recursion how we go all the way left and then process node - 
        O(h) space at one time and O(h + k) since have to visit at least the height of the tree nodes to get the leftmost node and then backtrack k times to get the kth smallest 

        pop 3
        stack = [4]

        go right 

        curr = curr.right 
        curr = None 

        process 4

        stack = 4
        curr = 5

        curr = curr.left = none
        process 5 
        '''

        stack = []
        curr = root
        n = 0

        while stack or curr:
            #go left 
            while curr:
                stack.append(curr)
                curr = curr.left

            #process 
            curr = stack.pop()
            n += 1
            
            if n == k:
                return curr.val
            
            #go right 
            curr = curr.right


            