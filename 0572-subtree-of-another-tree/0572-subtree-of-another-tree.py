class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def is_same(p, q):
            if not p and not q:
                return True
            if not p or not q or p.val != q.val:
                return False
            return is_same(p.left, q.left) and is_same(p.right, q.right)

        # An empty tree is always a valid subtree
        if not subRoot:
            return True
        # subRoot is non-empty, but root is empty -> impossible
        if not root:
            return False

        # Check if trees match right here, otherwise search left or right subtrees
        if is_same(root, subRoot):
            return True

        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
        