class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        if not nums:
            return None

        n = len(nums)
        root = TreeNode(nums[(n - 1) // 2])
        # Store (node, left_bound, right_bound) of the range that produced node
        stack = [(root, 0, n - 1)]

        while stack:
            node, left, right = stack.pop()
            mid = (left + right) // 2

            if mid + 1 <= right:
                r_mid = (mid + 1 + right) // 2
                node.right = TreeNode(nums[r_mid])
                stack.append((node.right, mid + 1, right))

            if left <= mid - 1:
                l_mid = (left + mid - 1) // 2
                node.left = TreeNode(nums[l_mid])
                stack.append((node.left, left, mid - 1))

        return root