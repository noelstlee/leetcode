# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: [TreeNode], val: int) -> Optional[TreeNode]:
        # base case
        if not root:
            return TreeNode(val)
        
        # finding the right place to insert
        if root.val > val: # traverse into left subtree
            root.left = self.insertIntoBST(root.left, val)
        elif root.val < val: # right subtree
            root.right = self.insertIntoBST(root.right, val)
        
        return root