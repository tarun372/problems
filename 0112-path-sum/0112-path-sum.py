 
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        
        if root is None:
            return False

        if root.left is None and root.right is None:
            if root.val == targetSum:
                return True
            else:
                return False
        
        current_sum = targetSum - root.val
        
        left_search = self.hasPathSum(root.left, current_sum)
        right_search = self.hasPathSum(root.right, current_sum)

        return left_search or right_search
        
        # if current_sum == targetSum and ( (current_node.left is not None) or (current_node.right is not None)): # trivial
        #     return False
            
        # if current_node.left is not None and current_node.right is not None:
        #     left_val = current_node.left.val
        #     right_val = current_node.right.val
        #     r_is_leaf = current_node.right.left is None and current_node.right.right is None
        #     l_is_leaf = current_node.left.left is None and current_node.left.right is None
            
        #     if (left_val + current_sum == targetSum and l_is_leaf) or (right_val + current_sum == targetSum and r_is_leaf):
        #         return True
        
        # if current_node.left is not None:
        #     left_val = current_node.left.val
        #     l_is_leaf = current_node.left.left is None and current_node.left.right is None
        #     if left_val + current_sum == targetSum and l_is_leaf:
        #         return True
        #     else:
        #         if current_node.right is not None:
        #             right_val = current_node.right.val
        #             r_is_leaf = current_node.right.left is None and current_node.right.right is None
        #             if right_val + current_sum == targetSum and r_is_leaf:
        #                 return True
        #             else:
        #                 return self.hasPathSum(current_node.right, targetSum - current_sum)
        #         else:
        #             return self.hasPathSum(current_node.left, targetSum - current_sum)

        # if current_node.right is not None:            
        #     right_val = current_node.right.val
        #     r_is_leaf = current_node.right.left is None and current_node.right.right is None
        #     if right_val + current_sum == targetSum and r_is_leaf:
        #         return True
        #     else:
        #         if current_node.left is not None:
        #             left_val = current_node.left.val
        #             l_is_leaf = current_node.left.left is None and current_node.left.right is None
        #             if left_val + current_sum == targetSum and l_is_leaf:
        #                 return True
        #             else:
        #                 return self.hasPathSum(current_node.left, targetSum - current_sum)
        #         else:
        #             return self.hasPathSum(current_node.right, targetSum - current_sum)

        # if current_node.right is not None:            
        #     right_val = current_node.right.val
        #     if right_val + current_sum != targetSum:
        #         return self.hasPathSum(current_node.left, targetSum - current_sum)
        #     else:
        #         return True
        