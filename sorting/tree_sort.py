from dataclasses import dataclass
from typing import List, Optional


@dataclass
class _TreeNode:
    value: int
    left: Optional["_TreeNode"] = None
    right: Optional["_TreeNode"] = None


def tree_sort(values: List[int]) -> List[int]:
    if not values:
        return []

    root = _TreeNode(values[0])

    for value in values[1:]:
        _insert(root, value)

    return _in_order_values(root)


# Inserção e percurso iterativos: com 10.000 valores, a versão recursiva
# pode passar do limite de recursão do Python em árvores desbalanceadas.
def _insert(root: _TreeNode, value: int) -> None:
    current_node = root

    while True:
        if value < current_node.value:
            if current_node.left is None:
                current_node.left = _TreeNode(value)
                return
            current_node = current_node.left
        else:
            if current_node.right is None:
                current_node.right = _TreeNode(value)
                return
            current_node = current_node.right


def _in_order_values(root: _TreeNode) -> List[int]:
    ordered_values = []
    pending_nodes: List[_TreeNode] = []
    current_node: Optional[_TreeNode] = root

    while pending_nodes or current_node is not None:
        while current_node is not None:
            pending_nodes.append(current_node)
            current_node = current_node.left

        visited_node = pending_nodes.pop()
        ordered_values.append(visited_node.value)
        current_node = visited_node.right

    return ordered_values
