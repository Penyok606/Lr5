# Визначення вузла дерева
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def kthSmallest(self, root: TreeNode, k: int) -> int:
        # Ін-ордер обхід (left → root → right)
        def inorder(node):
            return inorder(node.left) + [node.val] + inorder(node.right) if node else []

        values = inorder(root)
        return values[k - 1]
    
    # Приклад 1: [3,1,4,null,2], k = 1
root1 = TreeNode(3)
root1.left = TreeNode(1, None, TreeNode(2))
root1.right = TreeNode(4)

print(Solution().kthSmallest(root1, 1))  # Output: 1


# Приклад 2: [5,3,6,2,4,null,null,1], k = 3
root2 = TreeNode(5)
root2.left = TreeNode(3, TreeNode(2, TreeNode(1)), TreeNode(4))
root2.right = TreeNode(6)

print(Solution().kthSmallest(root2, 3))  # Output: 3