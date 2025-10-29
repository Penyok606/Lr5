from collections import defaultdict, deque

# Визначення вузла дерева
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def verticalTraversal(self, root: TreeNode):
        nodes = []  # список для збереження (col, row, val)

        # BFS з координатами
        def dfs(node, row, col):
            if not node:
                return
            nodes.append((col, row, node.val))
            dfs(node.left, row + 1, col - 1)
            dfs(node.right, row + 1, col + 1)

        dfs(root, 0, 0)

        # Сортуємо за (col, row, val)
        nodes.sort()

        # Групуємо за col
        res = defaultdict(list)
        for col, row, val in nodes:
            res[col].append(val)

        # Виводимо у порядку від мінімального col до максимального
        return [res[x] for x in sorted(res.keys())]
    
    # Приклад 1: [3,9,20,null,null,15,7]
root1 = TreeNode(3)
root1.left = TreeNode(9)
root1.right = TreeNode(20, TreeNode(15), TreeNode(7))

print(Solution().verticalTraversal(root1))
# Output: [[9], [3, 15], [20], [7]]


# Приклад 2: [1,2,3,4,5,6,7]
root2 = TreeNode(1)
root2.left = TreeNode(2, TreeNode(4), TreeNode(5))
root2.right = TreeNode(3, TreeNode(6), TreeNode(7))

print(Solution().verticalTraversal(root2))
# Output: [[4], [2], [1,5,6], [3], [7]]


# Приклад 3: [1,2,3,4,6,5,7]
root3 = TreeNode(1)
root3.left = TreeNode(2, TreeNode(4), TreeNode(6))
root3.right = TreeNode(3, TreeNode(5), TreeNode(7))

print(Solution().verticalTraversal(root3))
# Output: [[4], [2], [1,5,6], [3], [7]]
