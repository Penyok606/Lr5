# Визначення вузла дерева
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def minCameraCover(self, root: TreeNode) -> int:
        self.cameras = 0  # лічильник камер

        def dfs(node):
            if not node:
                return 2  # порожні вузли вважаються покритими

            left = dfs(node.left)
            right = dfs(node.right)

            # Якщо будь-яка дитина не покрита, ставимо камеру тут
            if left == 0 or right == 0:
                self.cameras += 1
                return 1  # цей вузол має камеру

            # Якщо будь-яка дитина має камеру — цей вузол покритий
            if left == 1 or right == 1:
                return 2  # покритий

            # Інакше — не покритий
            return 0

        # Якщо корінь не покритий — ставимо камеру
        if dfs(root) == 0:
            self.cameras += 1

        return self.cameras
    
    # Приклад 1: [0,0,null,0,0]
root1 = TreeNode(0)
root1.left = TreeNode(0)
root1.left.right = TreeNode(0)
root1.left.right.left = TreeNode(0)

print(Solution().minCameraCover(root1))  # Output: 1


# Приклад 2: [0,0,null,0,null,0,null,null,0]
root2 = TreeNode(0)
root2.left = TreeNode(0)
root2.left.left = TreeNode(0)
root2.left.left.right = TreeNode(0)
root2.left.left.right.left = TreeNode(0)

print(Solution().minCameraCover(root2))  # Output: 2