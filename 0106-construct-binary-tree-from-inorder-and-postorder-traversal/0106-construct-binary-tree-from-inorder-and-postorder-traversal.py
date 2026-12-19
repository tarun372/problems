class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        # Map each value to its index in inorder for O(1) root splits
        in_index = {val: idx for idx, val in enumerate(inorder)}
        post_idx = len(postorder) - 1

        def build(in_left, in_right):
            nonlocal post_idx
            # Base case: empty inorder range means no node belongs here
            if in_left > in_right:
                return None

            # Reading postorder backward yields roots in Root -> Right -> Left order
            root_val = postorder[post_idx]
            post_idx -= 1
            root = TreeNode(root_val)

            mid = in_index[root_val]

            # Must build right subtree before left to match reverse postorder
            root.right = build(mid + 1, in_right)
            root.left = build(in_left, mid - 1)
            return root

        return build(0, len(inorder) - 1)