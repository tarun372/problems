class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = []
        curr = root

        while curr or stack:
            # Drill down the left spine to reach the smallest unvisited node
            while curr:
                stack.append(curr)
                curr = curr.left

            # Pop the next smallest value in ascending order
            curr = stack.pop()
            k -= 1
            if k == 0:
                return curr.val

            # Step into the right subtree for the next larger elements
            curr = curr.right