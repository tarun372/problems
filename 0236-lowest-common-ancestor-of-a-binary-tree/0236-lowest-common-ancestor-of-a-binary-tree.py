class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        # Base case: hit an empty leaf, or found one of the target nodes
        if not root or root == p or root == q:
            return root

        # Search left and right subtrees
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        # If p and q sit in opposite subtrees, current node is their split point (LCA)
        if left and right:
            return root

        # Otherwise, pass whichever target (or already-found LCA) came back up
        return left or right