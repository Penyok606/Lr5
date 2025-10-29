# Визначення вузла дерева
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSymmetric(self, root: TreeNode) -> bool:
        # Якщо дерево порожнє — воно симетричне
        if not root:
            return True

        # Перевірка двох піддерев на дзеркальність
        def isMirror(left, right):
            # Якщо обидва None — дзеркальні
            if not left and not right:
                return True
            # Якщо лише одне з None — не симетричне
            if not left or not right:
                return False
            # Поточні значення рівні і піддерева дзеркальні
            return (left.val == right.val and
                    isMirror(left.left, right.right) and
                    isMirror(left.right, right.left))

        return isMirror(root.left, root.right)
    
    # Приклад 1: [1,2,2,3,4,4,3]
root1 = TreeNode(1)
root1.left = TreeNode(2, TreeNode(3), TreeNode(4))
root1.right = TreeNode(2, TreeNode(4), TreeNode(3))

print(Solution().isSymmetric(root1))  # True


# Приклад 2: [1,2,2,None,3,None,3]
root2 = TreeNode(1)
root2.left = TreeNode(2, None, TreeNode(3))
root2.right = TreeNode(2, None, TreeNode(3))

print(Solution().isSymmetric(root2))  # False