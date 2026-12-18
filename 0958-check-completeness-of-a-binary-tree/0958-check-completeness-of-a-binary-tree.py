class Solution:
    def isCompleteTree(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        curr_level = [root]
        seen_none = False

        while curr_level:
            next_level = []

            for node in curr_level:
                if not node:
                    seen_none = True
                else:
                    # Any real node seen after a gap violates completeness
                    if seen_none:
                        return False
                    next_level.append(node.left)
                    next_level.append(node.right)

            curr_level = next_level

        return True