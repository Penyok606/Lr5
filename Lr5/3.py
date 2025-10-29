# Визначення вузла дерева
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def invertTree(self, root: TreeNode) -> TreeNode:
        if not root:
            return None

        # Міняємо місцями ліву і праву гілку
        root.left, root.right = root.right, root.left

        # Рекурсивно інвертуємо піддерева
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root
    
    # Приклад 1: [4,2,7,1,3,6,9]
root1 = TreeNode(4)
root1.left = TreeNode(2, TreeNode(1), TreeNode(3))
root1.right = TreeNode(7, TreeNode(6), TreeNode(9))

inverted = Solution().invertTree(root1)
# Тепер дерево: [4,7,2,9,6,3,1]