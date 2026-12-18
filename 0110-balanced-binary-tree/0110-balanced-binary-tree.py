# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    balanced = True

    def getHeights(self, root: TreeNode | None) -> int:
        if root is None or not self.balanced:
            return 0
        hl = self.getHeights(root.left) + 1
        hr = self.getHeights(root.right) + 1
        if abs(hl - hr) > 1:
            self.balanced = False
            return 0
        return max(hl,hr)


    def isBalanced(self, root: TreeNode | None) -> bool:
        self.balanced = True
        self.getHeights(root)
        return self.balanced