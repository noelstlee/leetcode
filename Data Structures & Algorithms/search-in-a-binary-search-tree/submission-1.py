# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        # base case: also when target (val) is not found
        if not root:
            return None
        
        if val > root.val: # search right (larger nodes)
            return self.searchBST(root.right, val)
        elif val < root.val: # search left (smaller nodes)
            return self.searchBST(root.left, val)
        else:
            return TreeNode(root.val, root.left, root.right)