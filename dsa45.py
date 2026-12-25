import random

class BST:
    def __init__(self):
        self.root = None

    def insert(self, value):
        def insert_node(node, value):
            if node is None:
                return {"value": value, "left": None, "right": None}
            if value < node["value"]:
                node["left"] = insert_node(node["left"], value)
            elif value > node["value"]:
                node["right"] = insert_node(node["right"], value)
            return node

        self.root = insert_node(self.root, value)

    def search(self, value):
        node = self.root
        while node:
            if value == node["value"]:
                return True
            node = node["left"] if value < node["value"] else node["right"]
        return False

    def inorder(self):
        def traverse(node):
            if node:
                yield from traverse(node["left"])
                yield node["value"]
                yield from traverse(node["right"])

        return list(traverse(self.root))


values = random.sample(range(1, 101), 10)
tree = BST()
for value in values:
    tree.insert(value)

print("Random values:", values)
print("Sorted values:", tree.inorder())
print("Search 42:", tree.search(42))
