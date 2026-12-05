# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.isB = True
        def calDep(root: Optional[TreeNode]):
            if root == None:
                return 0

            left = calDep(root.left)
            right = calDep(root.right)

            if abs(left - right) > 1:
                self.isB = False
            return 1 + max(left , right)
        calDep(root) 
        return self.isB