# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        def findMinNode(root: Optional[TreeNode]) -> Optional[TreeNode]:
            curr = root
            while curr and curr.left:
                curr = curr.left
            return curr
        
        # base case
        if not root:
            return None
        
        # condition
        # search for target node (key)
        if key > root.val:
            root.right = self.deleteNode(root.right, key)
        elif key < root.val:
            root.left = self.deleteNode(root.left, key)
        else: # found the key
            # when child is 0 or 1
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            else: # when children is 2
                minNode = findMinNode(root.right)
                root.val = minNode.val
                root.right = self.deleteNode(root.right, minNode.val)
        return root