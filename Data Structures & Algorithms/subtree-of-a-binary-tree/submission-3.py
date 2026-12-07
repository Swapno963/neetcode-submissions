# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def traverse(root):
            if root == None:
                return False

            if root.val == subRoot.val:
                if isSame(root, subRoot):
                    return True    

            return traverse(root.left) or traverse(root.right)
            
        def isSame(root, subroot):
            if root == None and subroot == None:
                return True
            if root == None or subroot == None:
                return False 
                
            if root.val != subroot.val:
                return False
            return ( isSame(root.left, subroot.left) and isSame(root.right, subroot.right))

            
        return traverse(root)
    