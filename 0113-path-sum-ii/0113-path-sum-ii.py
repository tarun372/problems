class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
        if not root:
            return []

        res = []
        path = []
        stack = [(root, targetSum, False)]

        while stack:
            node, remaining, visited = stack.pop()

            if visited:
                path.pop()
                continue

            path.append(node.val)

            if not node.left and not node.right:
                if node.val == remaining:
                    res.append(path.copy())
                # Leaves have no children to visit, so pop immediately
                path.pop()
            else:
                # Push leave marker first so path pops after both subtrees finish
                stack.append((node, 0, True))
                next_remaining = remaining - node.val
                if node.right:
                    stack.append((node.right, next_remaining, False))
                if node.left:
                    stack.append((node.left, next_remaining, False))

        return res