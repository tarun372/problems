class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Map each value to its index in inorder for O(1) root splits
        in_index = {val: idx for idx, val in enumerate(inorder)}
        pre_idx = 0

        def build(in_left, in_right):
            nonlocal pre_idx
            # Base case: empty inorder range means no node belongs here
            if in_left > in_right:
                return None

            # Next unread element in preorder is the root of this subtree
            root_val = preorder[pre_idx]
            pre_idx += 1
            root = TreeNode(root_val)

            mid = in_index[root_val]

            # Must build left subtree before right to match preorder order
            root.left = build(in_left, mid - 1)
            root.right = build(mid + 1, in_right)
            return root

        return build(0, len(inorder) - 1)