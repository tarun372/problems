class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = 0

        def height(node):
            nonlocal diameter
            if not node:
                return 0

            left_h = height(node.left)
            right_h = height(node.right)

            # Longest path turning at this node has (left_h + right_h) edges
            diameter = max(diameter, left_h + right_h)

            # Return this subtree's height (in nodes) to its parent
            return 1 + max(left_h, right_h)

        height(root)
        return diameter