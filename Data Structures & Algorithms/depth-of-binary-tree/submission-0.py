# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.mx = 0
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def traverse(root: Optional[TreeNode], count :int):
            if root == None:
                return
            traverse(root.left, count+1)
            self.mx = max(self.mx, count)
            traverse(root.right, count+1)
        traverse(root, 1)
        return self.mx
        
        