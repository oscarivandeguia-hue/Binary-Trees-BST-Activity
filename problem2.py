# Problem 2: Height & Size Toolkit
# Uses the same binary tree from Problem 1.

from collections import deque


class Node:
    """A single node in a binary tree."""
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def build_tree():
    """Build the exact tree shown in the activity."""
    root = Node(15)
    root.left = Node(10)
    root.right = Node(25)

    root.left.left = Node(4)
    root.left.right = Node(12)

    root.right.left = Node(20)
    root.right.right = Node(30)

    root.left.left.left = Node(2)
    root.left.left.right = Node(6)

    return root


def size(node):
    """Return the total number of nodes using recursion."""
    if node is None:
        return 0
    return 1 + size(node.left) + size(node.right)


def height(node):
    """Return height in edges. An empty tree has height -1."""
    if node is None:
        return -1
    left_height = height(node.left)
    right_height = height(node.right)
    return 1 + max(left_height, right_height)


def iterative_size(root):
    """Count nodes without recursion, using level-order traversal."""
    if root is None:
        return 0

    count = 0
    queue = deque([root])

    while queue:
        node = queue.popleft()
        count += 1

        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)

    return count


if __name__ == "__main__":
    root = build_tree()

    print("Size:", size(root))
    print("Height:", height(root))
    print("Iterative size:", iterative_size(root))
