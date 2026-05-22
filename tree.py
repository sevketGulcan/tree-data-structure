class TreeNode:
    def __init__(self, data):
        self.data = data
        self.children = []

    def add_child(self, child):
        self.children.append(child)

# Create nodes
root = TreeNode("Electronics")
laptop = TreeNode("Laptop")
phone = TreeNode("Phone")

# Build the tree
root.add_child(laptop)
root.add_child(phone)