class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        stack = [(root, False)]
        heights = {}

        while stack:
            node, visited = stack.pop()

            if visited:
                left_h = heights.pop(node.left) if node.left else 0
                right_h = heights.pop(node.right) if node.right else 0
                if abs(left_h - right_h) > 1:
                    return False
                heights[node] = 1 + max(left_h, right_h)
            else:
                # Push parent first so children finish before it is popped
                stack.append((node, True))
                if node.right:
                    stack.append((node.right, False))
                if node.left:
                    stack.append((node.left, False))

        return True