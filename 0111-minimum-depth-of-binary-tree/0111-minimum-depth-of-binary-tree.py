class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        curr_level = [root]
        depth = 1

        while curr_level:
            next_level = []

            for node in curr_level:
                # First leaf found level-by-level guarantees minimum depth
                if not node.left and not node.right:
                    return depth
                if node.left:
                    next_level.append(node.left)
                if node.right:
                    next_level.append(node.right)

            curr_level = next_level
            depth += 1