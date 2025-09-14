import time


class BSTNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinarySearchTree:
    """core operations"""

    def __init__(self):
        self.root = None

    def insert(self, data):
        """Insert new node with given data"""
        if self.root is None:
            self.root = BSTNode(data)
            print(f"✓ Inserted {data} as root")
        else:
            self._insert_recursive(self.root, data)

    def _insert_recursive(self, node, data):
        """Insertion"""
        if data < node.data:
            if node.left is None:
                node.left = BSTNode(data)
                print(f"✓ Inserted {data} to the left of {node.data}")
            else:
                self._insert_recursive(node.left, data)
        elif data > node.data:
            if node.right is None:
                node.right = BSTNode(data)
                print(f"✓ Inserted {data} to the right of {node.data}")
            else:
                self._insert_recursive(node.right, data)
        else:
            print(f"✗ Value {data} already exists in the tree")

    def search(self, data):
        """Search for a value in the tree"""
        path = []
        result = self._search_recursive(self.root, data, path)
        if result:
            print(f"✓ Found {data} | Path: {' → '.join(map(str, path))}")
        else:
            print(f"✗ {data} not found | Searched path: {' → '.join(map(str, path))}")
        return result

    def _search_recursive(self, node, data, path):
        """Recursive search with path tracking"""
        if node is None:
            return False

        path.append(node.data)

        if data == node.data:
            return True
        elif data < node.data:
            return self._search_recursive(node.left, data, path)
        else:
            return self._search_recursive(node.right, data, path)

    def delete(self, data):
        """Delete a node from the tree"""
        if self.root is None:
            print("✗ Cannot delete from empty tree")
            return

        self.root = self._delete_recursive(self.root, data)

    def _delete_recursive(self, node, data):
        """Deletion"""
        if node is None:
            print(f"✗ Value {data} not found for deletion")
            return node

        if data < node.data:
            node.left = self._delete_recursive(node.left, data)
        elif data > node.data:
            node.right = self._delete_recursive(node.right, data)
        else:
            # Node to be deleted found
            print(f"✓ Deleting {data}")

            # Case 1: No children (leaf node)
            if node.left is None and node.right is None:
                return None

            # Case 2: One child
            elif node.left is None:
                return node.right
            elif node.right is None:
                return node.left

            # Case 3: Two children
            else:
                successor = self._find_min(node.right)
                node.data = successor.data
                node.right = self._delete_recursive(node.right, successor.data)

        return node

    def _find_min(self, node):
        """Find the minimum value node in a subtree"""
        while node.left is not None:
            node = node.left
        return node

    def inorder_traversal(self):
        """Inorder traversal (Left-Root-Right) -sorted order"""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.data)
            self._inorder_recursive(node.right, result)

    def preorder_traversal(self):
        """Preorder traversal (Root-Left-Right)"""
        result = []
        self._preorder_recursive(self.root, result)
        return result

    def _preorder_recursive(self, node, result):
        if node is not None:
            result.append(node.data)
            self._preorder_recursive(node.left, result)
            self._preorder_recursive(node.right, result)

    def postorder_traversal(self):
        """Postorder traversal (Left-Right-Root)"""
        result = []
        self._postorder_recursive(self.root, result)
        return result

    def _postorder_recursive(self, node, result):
        if node is not None:
            self._postorder_recursive(node.left, result)
            self._postorder_recursive(node.right, result)
            result.append(node.data)

    def find_min(self):
        """Min value in the tree"""
        if self.root is None:
            return None
        node = self.root
        while node.left is not None:
            node = node.left
        return node.data

    def find_max(self):
        """Max value in the tree"""
        if self.root is None:
            return None
        node = self.root
        while node.right is not None:
            node = node.right
        return node.data

    def height(self):
        """Height of the tree"""
        return self._height_recursive(self.root)

    def _height_recursive(self, node):
        if node is None:
            return -1
        left_height = self._height_recursive(node.left)
        right_height = self._height_recursive(node.right)
        return max(left_height, right_height) + 1

    def display_tree(self):
        """Displays the tree visually using ASCII art"""
        if self.root is None:
            print("Tree is empty")
            return

        print("\n" + "=" * 60)
        print("           BINARY SEARCH TREE VISUALIZATION")
        print("=" * 60)
        self._print_tree(self.root, 0, True, "")
        print("=" * 60)

    def _print_tree(self, node, level, is_right, prefix):
        """Recursive tree printing function with formatting"""
        if node is not None:
            self._print_tree(node.right, level + 1, True, prefix + ("│   " if not is_right and level > 0 else "    "))

            branch = "└── " if is_right else "┌── "
            print(prefix + branch + str(node.data))

            self._print_tree(node.left, level + 1, False, prefix + ("│   " if is_right and level > 0 else "    "))


def display_menu():
    """Main menu"""
    print("\n" + "=" * 50)
    print("           BINARY SEARCH TREE OPERATIONS")
    print("=" * 50)
    print("1. Insert value")
    print("2. Search value")
    print("3. Delete value")
    print("4. Display tree structure")
    print("5. Show traversals")
    print("6. Find minimum value")
    print("7. Find maximum value")
    print("8. Show tree height")
    print("9. Clear tree")
    print("0. Exit")
    print("=" * 50)


def get_valid_input(prompt, input_type=int):
    """Get valid input from user with error handling"""
    while True:
        try:
            value = input_type(input(prompt))
            return value
        except ValueError:
            print(f"✗ Invalid input. Please enter a valid {input_type.__name__}.")


def main():
    """Entry"""
    bst = BinarySearchTree()

    print("🌳 Welcome to Binary Search Tree Implementation!")
    print("This program demonstrates BST operations with manual implementation.")

    while True:
        display_menu()
        choice = get_valid_input("Enter your choice (integer): ", int)

        if choice == 1:
            print("\n--- INSERT OPERATION ---")
            value = get_valid_input("Enter value to insert: ", int)
            bst.insert(value)

        elif choice == 2:
            print("\n--- SEARCH OPERATION ---")
            value = get_valid_input("Enter value to search: ", int)
            bst.search(value)

        elif choice == 3:
            print("\n--- DELETE OPERATION ---")
            value = get_valid_input("Enter value to delete: ", int)
            bst.delete(value)

        elif choice == 4:
            print("\n--- TREE STRUCTURE ---")
            bst.display_tree()

        elif choice == 5:
            print("\n--- TREE TRAVERSALS ---")
            if bst.root is None:
                print("Tree is empty")
            else:
                inorder = bst.inorder_traversal()
                preorder = bst.preorder_traversal()
                postorder = bst.postorder_traversal()

                print(f"Inorder   (L-R-Rt): {inorder}")
                print(f"Preorder  (Rt-L-R): {preorder}")
                print(f"Postorder (L-R-Rt): {postorder}")
                print("\nNote: Inorder traversal gives sorted order")

        elif choice == 6:
            print("\n--- MINIMUM VALUE ---")
            min_val = bst.find_min()
            if min_val is not None:
                print(f"Minimum value: {min_val}")
            else:
                print("Tree is empty")

        elif choice == 7:
            print("\n--- MAXIMUM VALUE ---")
            max_val = bst.find_max()
            if max_val is not None:
                print(f"Maximum value: {max_val}")
            else:
                print("Tree is empty")

        elif choice == 8:
            print("\n--- TREE HEIGHT ---")
            height = bst.height()
            print(f"Tree height: {height}")
            if height >= 0:
                print(f"Number of levels: {height + 1}")

        elif choice == 9:
            print("\n--- CLEAR TREE ---")
            confirm = input("Are you sure you want to clear the tree? (y/n): ")
            if confirm.lower() == 'y':
                bst.root = None
                print("✓ Tree cleared successfully")
            else:
                print("Clear operation cancelled")

        elif choice == 0:
            print("\n🌳 Thank you for using Binary Search Tree Implementation!")
            print("Program terminated.")
            break

        else:
            print("✗ Invalid choice. Please select a valid number from the menu.")

        # Pause for 1.0 seconds before continuing
        time.sleep(1.0)


if __name__ == "__main__":
    main()
