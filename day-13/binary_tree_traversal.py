"""Day 13: binary tree traversal.

Build a small binary search tree by inserting values, then walk it
three ways: in-order (sorted), pre-order, and post-order.
"""


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def insert(root, value):
    """Insert value into a binary search tree; return the root."""
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    elif value > root.value:
        root.right = insert(root.right, value)
    return root


def inorder(root):
    if root is None:
        return []
    return inorder(root.left) + [root.value] + inorder(root.right)


def preorder(root):
    if root is None:
        return []
    return [root.value] + preorder(root.left) + preorder(root.right)


def postorder(root):
    if root is None:
        return []
    return postorder(root.left) + postorder(root.right) + [root.value]


if __name__ == "__main__":
    root = None
    for value in [5, 3, 8, 1, 4, 7, 9]:
        root = insert(root, value)

    # In-order traversal of a BST yields values in sorted order.
    assert inorder(root) == [1, 3, 4, 5, 7, 8, 9]
    assert preorder(root) == [5, 3, 1, 4, 8, 7, 9]
    assert postorder(root) == [1, 4, 3, 7, 9, 8, 5]
    assert inorder(None) == []
    # Duplicates are ignored.
    insert(root, 5)
    assert inorder(root) == [1, 3, 4, 5, 7, 8, 9]

    print("in-order:  ", inorder(root))
    print("pre-order: ", preorder(root))
    print("post-order:", postorder(root))
    print("All tests passed.")
