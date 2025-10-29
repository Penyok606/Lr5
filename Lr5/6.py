# Визначення вузла дерева
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxPathSum(self, root: TreeNode) -> int:
        self.max_sum = float('-inf')  # глобальний максимум

        def helper(node):
            if not node:
                return 0

            # Ігноруємо негативні шляхи (якщо вони зменшують суму)
            left_max = max(helper(node.left), 0)
            right_max = max(helper(node.right), 0)

            # Обчислюємо суму через поточний вузол (може включати обидві гілки)
            current_sum = node.val + left_max + right_max

            # Оновлюємо глобальний максимум
            self.max_sum = max(self.max_sum, current_sum)

            # Повертаємо максимум гілки, що йде вниз (лише одна сторона)
            return node.val + max(left_max, right_max)

        helper(root)
        return self.max_sum
    
    # Приклад 1: [1,2,3]
root1 = TreeNode(1)
root1.left = TreeNode(2)
root1.right = TreeNode(3)

print(Solution().maxPathSum(root1))  # Output: 6 (2 -> 1 -> 3)


# Приклад 2: [-10,9,20,null,null,15,7]
root2 = TreeNode(-10)
root2.left = TreeNode(9)
root2.right = TreeNode(20, TreeNode(15), TreeNode(7))

print(Solution().maxPathSum(root2))  # Output: 42 (15 -> 20 -> 7)