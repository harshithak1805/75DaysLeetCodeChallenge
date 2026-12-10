# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        def maxi(root):
            if not root:
                return 0
            left=maxi(root.left)
            right=maxi(root.right)
            return 1+max(left,right)
        return maxi(root)
