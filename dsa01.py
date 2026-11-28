class Node:
    def __init__(self, score):
        self.score = score
        self.left = None
        self.right = None       


class BST:
    def __init__(self):
        self.root = None

    def insert(self, root, score):
        if root is None:
            return Node(score)
        if score < root.score:
            root.left = self.insert(root.left, score)
        else:
            root.right = self.insert(root.right, score)
        return root

    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.score, end=" ")
            self.inorder(root.right)

    def find_min(self, root):
        while root.left:
            root = root.left
        return root.score

    def find_max(self, root):
        while root.right:
            root = root.right
        return root.score

    def count_above_50(self, root):
        if root is None:
            return 0
        count = self.count_above_50(root.left)
        count += self.count_above_50(root.right)
        if root.score > 50:
            count += 1
        return count

    def search(self, root, score):
        if root is None:
            return False
        if root.score == score:
            return True
        if score < root.score:
            return self.search(root.left, score)
        return self.search(root.right, score)

    def total_sum(self, root):
        if root is None:
            return 0
        return (
            root.score
            + self.total_sum(root.left)
            + self.total_sum(root.right)
        )

    def total_nodes(self, root):
        if root is None:
            return 0
        return (
            1
            + self.total_nodes(root.left)
            + self.total_nodes(root.right)
        )


scores = [45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]
bst = BST()

for score in scores:
    bst.root = bst.insert(bst.root, score)

print("Scores in Ascending Order:", end="")
bst.inorder(bst.root)
print("\n\nLowest Score :", bst.find_min(bst.root))
print("Highest Score:", bst.find_max(bst.root))
print("Students Scoring Above 50:", bst.count_above_50(bst.root))

search_score = int(input("Enter score to search: "))
if bst.search(bst.root, search_score):
    print("Score Found")
else:
    print("Score Not Found")

total = bst.total_sum(bst.root)
count = bst.total_nodes(bst.root)
average = total / count
print("Average Score:", average)
