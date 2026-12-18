# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class FindElements:
    
    def __init__(self, root: TreeNode | None):
        self.s = set()
        if root is None:
            return
        root.val = 0
        self.recover(root)

    def recover(self, root):
        if root is None:
            return
        self.s.add(root.val)
        if root.left:
            root.left.val = 2 * root.val + 1
        self.recover(root.left)
        if root.right:
            root.right.val = 2 * root.val + 2
        self.recover(root.right)
        

    def find(self, target: int) -> bool:
        if target in self.s:
            return True
        return False


# Your FindElements object will be instantiated and called as such:
# obj = FindElements(root)
# param_1 = obj.find(target)