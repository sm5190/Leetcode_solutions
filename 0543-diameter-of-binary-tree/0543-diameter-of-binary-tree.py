# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        maxi=0

        
        def height(node):
            nonlocal maxi
            if node==None:
                return 0

            lh=height(node.left)
            rh=height(node.right)

            # diameter[0]=max(diameter[0], lh+rh)
            maxi=max(maxi, lh+rh)
            return 1+ max(lh,rh)

        # diameter= [0]
        height(root)

        # return diameter[0]
        return maxi