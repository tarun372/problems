class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Both empty -> identical at this branch
        if not p and not q:
            return True
        # Only one empty, or values differ -> not identical
        if not p or not q or p.val != q.val:
            return False

        # Compare left subtrees AND right subtrees
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)