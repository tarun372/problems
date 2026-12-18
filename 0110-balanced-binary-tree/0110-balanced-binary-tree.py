class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def height(node):
            if not node:
                return 0

            left_h = height(node.left)
            if left_h == -1:
                return -1  # Left subtree already unbalanced -> stop early

            right_h = height(node.right)
            if right_h == -1:
                return -1  # Right subtree already unbalanced -> stop early

            if abs(left_h - right_h) > 1:
                return -1  # Current node violates |left - right| <= 1

            return 1 + max(left_h, right_h)

        return height(root) != -1