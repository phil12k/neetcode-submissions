# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        inorder_map = {val:i for i,val in enumerate(inorder)}
        i=len(postorder)-1

        def dfs(l,r):
            nonlocal i
            if l>r:
                return None

            root = TreeNode(postorder[i])
            i-=1
            mid = inorder_map[root.val]
            root.right =  dfs(mid+1,r)
            root.left  =  dfs(l,mid-1)
            return root


        return dfs(0, len(postorder)-1)