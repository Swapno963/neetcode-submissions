# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.mx = 0

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def calDep(root: Optional[TreeNode]):
            if root == None:
                return 0

            left = calDep(root.left)
            right = calDep(root.right)
            self.mx = max(left + right, self.mx)
            return 1 + max(left , right)
        calDep(root) 

        return self.mx