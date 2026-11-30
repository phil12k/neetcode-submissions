# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []

        if not root:
            return []

        q = deque([root])
        rev= True

        while(q):
            size = len(q)
            level = []

            for _ in range(size):

                node = q.popleft()

                level.append(node.val)

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            rev = not rev
            if rev == True:
                level.reverse()
                res.append(level)
            else:
                res.append(level)
            
            
        
        return res
            



        
        