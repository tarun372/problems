class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        max_sum = root.val

        def max_gain(node):
            nonlocal max_sum
            if not node:
                return 0

            # Drop any child branch whose total gain is negative
            left_gain = max(max_gain(node.left), 0)
            right_gain = max(max_gain(node.right), 0)

            # Best path turning (splitting) at this node
            max_sum = max(max_sum, left_gain + node.val + right_gain)

            # Pass only the stronger single branch upward (a path cannot fork)
            return node.val + max(left_gain, right_gain)

        max_gain(root)
        return max_sum