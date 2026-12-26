# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        res = root.val

        def dfs(root):
            nonlocal res
            if root is None:
                return 0

            l = max(dfs(root.left), 0)
            r = max(dfs(root.right), 0)

            res = max(res,l+r+root.val)

            return root.val + max(l,r)
        
        dfs(root)
        return res

            

        