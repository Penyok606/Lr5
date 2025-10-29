# Визначення вузла дерева
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def recoverFromPreorder(self, traversal: str) -> TreeNode:
        i = 0
        n = len(traversal)
        stack = []

        while i < n:
            depth = 0
            while i < n and traversal[i] == '-':
                depth += 1
                i += 1

            val = 0
            while i < n and traversal[i].isdigit():
                val = val * 10 + int(traversal[i])
                i += 1

            node = TreeNode(val)

            # Якщо глибина менша або рівна, піднімаємося по стеку
            while len(stack) > depth:
                stack.pop()

            # Додаємо вузол як дитину
            if stack:
                parent = stack[-1]
                if not parent.left:
                    parent.left = node
                else:
                    parent.right = node

            stack.append(node)

        # Корінь — перший елемент стеку
        return stack[0] if stack else None
def print_tree(root):
    """Друк дерева у вигляді BFS списку для перевірки"""
    from collections import deque
    res = []
    q = deque([root])
    while q:
        node = q.popleft()
        if node:
            res.append(node.val)
            q.append(node.left)
            q.append(node.right)
        else:
            res.append(None)
    # Обрізаємо кінцеві None
    while res and res[-1] is None:
        res.pop()
    return res


# Приклад 1
traversal1 = "1-2--3--4-5--6--7"
root1 = Solution().recoverFromPreorder(traversal1)
print(print_tree(root1))  # [1,2,5,3,4,6,7]

# Приклад 2
traversal2 = "1-2--3---4-5--6---7"
root2 = Solution().recoverFromPreorder(traversal2)
print(print_tree(root2))  # [1,2,5,3,None,6,None,4,None,7]

# Приклад 3
traversal3 = "1-401--349---90--88"
root3 = Solution().recoverFromPreorder(traversal3)
print(print_tree(root3))  # [1,401,None,349,88,90]
