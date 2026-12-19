class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
        res = []
        path = []

        def dfs(node, remaining):
            if not node:
                return

            path.append(node.val)

            # Snapshot the path only at a true leaf matching the remaining sum
            if not node.left and not node.right:
                if node.val == remaining:
                    res.append(path.copy())
            else:
                next_remaining = remaining - node.val
                dfs(node.left, next_remaining)
                dfs(node.right, next_remaining)

            # Undo the choice before returning to the parent branch
            path.pop()

        dfs(root, targetSum)
        return res