# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if subRoot is None: return True
        if root is None and subRoot: return False

        def st(p,q):
            if p is None and q is None: return True
            elif p is None or q is None: return False
            elif p.val!=q.val: return False
            return st(p.left,q.left) and st(p.right,q.right)
        
        def subt(p,q):
            if p is None: return False
            if st(p,q): return True
            return subt(p.left,q) or subt(p.right,q)

        return subt(root,subRoot)

