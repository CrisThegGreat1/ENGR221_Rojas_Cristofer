"""Author: Cristofer Rojas
Last updated: November 16, 2026
Tree node representation, relationships, and recursive traversal helpers.
"""

from enum import Enum


class TreeNode:
    def __init__(self, name, node_type, data=None):
        self.name = name
        self.node_type = node_type
        self.data = data
        self.parent = None
        self.children = []


    def add_child(self, child) -> None:
        """Attach a child node and set its parent to this node."""
        if child not in self.children:
            if child.parent is not None and child.parent is not self:
                child.parent.remove_child(child)
            self.children.append(child)
        child.parent = self


    def remove_child(self, child) -> None:
        """Detach the given child if it belongs to this node."""
        if child in self.children:
            self.children.remove(child)
            child.parent = None


    def is_leaf(self) -> bool:
        """Return True if this node has no children."""
        return len(self.children) == 0


    def depth(self) -> int:
        """Count the edges between this node and the root."""
        return 0 if self.parent is None else 1 + self.parent.depth()


    def height(self) -> int:
        """Return the longest downward path to a leaf, in edges."""
        return 0 if self.is_leaf() else 1 + max(child.height() for child in self.children)


    def find(self, name):
        """Find a named node by recursively searching this subtree."""
        if self.name == name:
            return self
        for child in self.children:
            result = child.find(name)
            if result is not None:
                return result
        return None


    def print_tree(self, indent=0):
        """ Prints the tree with indentation. """
        print("    " * indent + str(self))

        for child in self.children:
            child.print_tree(indent + 1)


    def __str__(self):
        return self.name
    

    class NodeType(Enum):
        SCHOOL = "School"
        PROGAM = "Program"
        FACULTY = "Faculty"

        @classmethod
        def init_from_str(cls, node_type):
            return cls[node_type.strip().upper()]

if __name__ == "__main__":
    root = TreeNode("Engineering", TreeNode.NodeType.SCHOOL)

    comp_e = TreeNode("CompE", TreeNode.NodeType.PROGAM)
    root.add_child(comp_e)

    ee = TreeNode("EE", TreeNode.NodeType.PROGAM)
    root.add_child(ee)

    kubota = TreeNode("Kubota", TreeNode.NodeType.FACULTY)
    comp_e.add_child(kubota)

    qin = TreeNode("Qin", TreeNode.NodeType.FACULTY)
    comp_e.add_child(qin)

    root.print_tree()