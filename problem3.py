# Problem 3: Binary Search Tree (BST) from Scratch
# Implements insert, search, delete, and inorder without a tree library.


class Node:
    """A single node in a binary search tree."""
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    """Binary Search Tree with unique keys."""
    def __init__(self):
        self.root = None

    def insert(self, key):
        """Insert a key. Duplicate keys are ignored."""
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)

        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)

        return node

    def search(self, key):
        """Return True if the key exists; otherwise return False."""
        current = self.root

        while current is not None:
            if key == current.key:
                return True
            if key < current.key:
                current = current.left
            else:
                current = current.right

        return False

    def _min_value_node(self, node):
        """Find the smallest key in a subtree."""
        current = node
        while current.left is not None:
            current = current.left
        return current

    def delete(self, key):
        """Delete a key if it exists."""
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None

        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            # Case 1: no child, or Case 2: one child.
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left

            # Case 3: two children. Use the inorder successor.
            successor = self._min_value_node(node.right)
            node.key = successor.key
            node.right = self._delete(node.right, successor.key)

        return node

    def inorder(self):
        """Return all keys in ascending order."""
        result = []

        def traverse(node):
            if node is None:
                return
            traverse(node.left)
            result.append(node.key)
            traverse(node.right)

        traverse(self.root)
        return result


if __name__ == "__main__":
    bst = BST()

    for key in [50, 30, 70, 20, 40, 60, 80, 35, 45]:
        bst.insert(key)

    print(bst.inorder())       # line A
    print(bst.search(35))      # line B
    print(bst.search(99))      # line C

    bst.delete(20)             # leaf
    bst.delete(40)             # node with two children

    print(bst.inorder())       # line D
