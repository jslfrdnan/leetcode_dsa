# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def sortedArrayToBST(self, nums):
        """
        :type nums: List[int]
        :rtype: Optional[TreeNode]
        """
        def helper(l, r):
            if l > r:
                return
            mid = (l + r) / 2
            tree = TreeNode(nums[mid])
            tree.left = helper(l, mid - 1)
            tree.right = helper(mid + 1, r)
            return tree
        return helper(0, len(nums) - 1)
        