class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def serialize(node, parts):
            if not node:
                parts.append("#")
                return
            # Leading comma prevents partial digit matches (e.g., "2" matching inside "12")
            parts.append(f",{node.val}")
            serialize(node.left, parts)
            serialize(node.right, parts)

        root_parts, sub_parts = [], []
        serialize(root, root_parts)
        serialize(subRoot, sub_parts)

        return "".join(sub_parts) in "".join(root_parts)