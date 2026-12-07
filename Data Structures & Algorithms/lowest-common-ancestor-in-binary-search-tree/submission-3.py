# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        ancestor = root
        small = min(p.val, q.val)
        big = max(p.val, q.val)
        while not (small <= ancestor.val and ancestor.val <= big):
            if ancestor.val > big:
                ancestor = ancestor.left
                continue
            elif ancestor.val < small:
                ancestor = ancestor.right
                continue
        return ancestor
            
        