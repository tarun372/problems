class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if not root:
            return False

        # Store (node, remaining sum needed starting from this node)
        stack = [(root, targetSum)]

        while stack:
            node, remaining = stack.pop()

            if not node.left and not node.right and node.val == remaining:
                return True

            next_remaining = remaining - node.val
            if node.right:
                stack.append((node.right, next_remaining))
            if node.left:
                stack.append((node.left, next_remaining))

        return False