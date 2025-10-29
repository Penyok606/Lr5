from collections import deque

# Визначення вузла дерева
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Codec:
    # ---------------------- СЕРІАЛІЗАЦІЯ ----------------------
    def serialize(self, root: TreeNode) -> str:
        """Перетворює дерево у рядок."""
        if not root:
            return ""

        result = []
        queue = deque([root])

        while queue:
            node = queue.popleft()
            if node:
                result.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
            else:
                result.append("null")

        # Видаляємо непотрібні null в кінці
        while result and result[-1] == "null":
            result.pop()

        return ",".join(result)

    # -------------------- ДЕСЕРІАЛІЗАЦІЯ --------------------
    def deserialize(self, data: str) -> TreeNode:
        """Відновлює дерево з рядка."""
        if not data:
            return None

        values = data.split(",")
        root = TreeNode(int(values[0]))
        queue = deque([root])
        i = 1

        while queue and i < len(values):
            node = queue.popleft()

            # Лівий вузол
            if i < len(values) and values[i] != "null":
                node.left = TreeNode(int(values[i]))
                queue.append(node.left)
            i += 1

            # Правий вузол
            if i < len(values) and values[i] != "null":
                node.right = TreeNode(int(values[i]))
                queue.append(node.right)
            i += 1

        return root
    
    # Приклад 1: [1,2,3,null,null,4,5]
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3, TreeNode(4), TreeNode(5))

codec = Codec()
data = codec.serialize(root)
print("Серіалізовано:", data)  # "1,2,3,null,null,4,5"

tree = codec.deserialize(data)
print("Після десеріалізації:", codec.serialize(tree))  # "1,2,3,null,null,4,5"


# Приклад 2: []
root2 = None
data2 = codec.serialize(root2)
print("Серіалізовано:", data2)  # ""
print("Після десеріалізації:", codec.serialize(codec.deserialize(data2)))  # ""