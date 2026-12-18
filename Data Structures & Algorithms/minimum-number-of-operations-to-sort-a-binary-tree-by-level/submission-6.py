# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def minimumOperations(self, root: Optional[TreeNode]) -> int:
        c=0
        if root is None:
            return 0

        q = deque([root])

        while(q):
            level=[]
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            new_level = sorted(level)
            pos = {val: i for i, val in enumerate(level)}

            for i in range(len(level)):
                if level[i] != new_level[i]:
                    j = pos[new_level[i]]

                    pos[level[i]] = j
                    pos[level[j]] = i
            
                    level[i], level[j] = level[j], level[i]
                    c += 1

        return c
            

        