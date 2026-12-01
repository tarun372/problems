class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        def is_mirror(t1, t2):
            # Both empty -> symmetric
            if not t1 and not t2:
                return True
            # Only one empty, or values differ -> not symmetric
            if not t1 or not t2 or t1.val != t2.val:
                return False

            # Check outer pair AND inner pair
            return is_mirror(t1.left, t2.right) and is_mirror(t1.right, t2.left)

        return is_mirror(root.left, root.right) if root else True