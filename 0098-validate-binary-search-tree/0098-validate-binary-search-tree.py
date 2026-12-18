class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def validate(node, low, high):
            if not node:
                return True
            # Current node must lie strictly inside (low, high)
            if not (low < node.val < high):
                return False

            # Left tightens upper bound; right tightens lower bound
            return (
                validate(node.left, low, node.val)
                and validate(node.right, node.val, high)
            )

        return validate(root, float("-inf"), float("inf"))