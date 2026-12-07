class Solution:
    def lcaDeepestLeaves(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def dfs(node):
            # Base case: empty node has no LCA and height 0
            if not node:
                return None, 0

            left_lca, left_depth = dfs(node.left)
            right_lca, right_depth = dfs(node.right)

            # Left side is deeper -> deepest leaves only exist on the left
            if left_depth > right_depth:
                return left_lca, left_depth + 1
            # Right side is deeper -> deepest leaves only exist on the right
            if right_depth > left_depth:
                return right_lca, right_depth + 1
            # Both sides reach the exact same max depth -> current node is the LCA
            return node, left_depth + 1

        lca, _ = dfs(root)
        return lca