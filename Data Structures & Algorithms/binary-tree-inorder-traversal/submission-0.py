# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def __init__(self):
        self.res = []
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # base case 
        if root == None:
            return []

        # body
        self.inorderTraversal(root.left)
        self.res.append(root.val)
        # print(root.val, " ")
        self.inorderTraversal(root.right)

        return self.res