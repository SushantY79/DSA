# DSA: Depth-First Search on a binary tree

class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def inorder(root):
    if root is None:
        return []
    return inorder(root.left) + [root.value] + inorder(root.right)


# Example
root = Node(4, Node(2, Node(1), Node(3)), Node(6, Node(5), Node(7)))
print(inorder(root))  # [1, 2, 3, 4, 5, 6, 7]
