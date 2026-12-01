# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isBalanced(self, root):
        balance=[0]
        def dmm(root):
            if root is None:
                return 0
            left=dmm(root.left)
            if left==-1:
                return -1

            right=dmm(root.right)
            if right==-1:
                return -1

            if abs(right-left) >1:
                return -1

            return 1+max(left,right)
        return dmm(root)!=-1
