from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, List, Tuple, Dict
from collections import defaultdict, deque

@dataclass
class TreeNode:
    val: int
    left: Optional["TreeNode"] = None
    right: Optional["TreeNode"] = None


# 1. Те саме дерево
def is_same_tree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    if p is None and q is None:
        return True
    if p is None or q is None:
        return False
    if p.val != q.val:
        return False
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)


# 2. Симетричне дерево
def is_symmetric(root: Optional[TreeNode]) -> bool:
    def mirror(a: Optional[TreeNode], b: Optional[TreeNode]) -> bool:
        if a is None and b is None:
            return True
        if a is None or b is None:
            return False
        if a.val != b.val:
            return False
        return mirror(a.left, b.right) and mirror(a.right, b.left)

    return mirror(root.left, root.right) if root else True


# 3. Інвертувати бінарне дерево
def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    if root is None:
        return None
    root.left, root.right = root.right, root.left
    invert_tree(root.left)
    invert_tree(root.right)
    return root


# 4. K-й найменший елемент у BST
def kth_smallest(root: TreeNode, k: int) -> int:
    stack = []
    cur = root
    while cur is not None or stack:
        while cur is not None:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        k -= 1
        if k == 0:
            return cur.val
        cur = cur.right
    raise ValueError("k is out of range")


# 5. Серіалізація та десеріалізація бінарного дерева
class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []
        def dfs(node: Optional[TreeNode]):
            if node is None:
                res.append("#")
                return
            res.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return ",".join(res)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        it = iter(data.split(","))
        def dfs() -> Optional[TreeNode]:
            v = next(it)
            if v == "#":
                return None
            node = TreeNode(int(v))
            node.left = dfs()
            node.right = dfs()
            return node
        return dfs()


# 6. Двійкове дерево: максимальна сума шляху
def max_path_sum(root: TreeNode) -> int:
    best = -10**18
    def gain(node: Optional[TreeNode]) -> int:
        nonlocal best
        if node is None:
            return 0
        left = max(0, gain(node.left))
        right = max(0, gain(node.right))
        best = max(best, node.val + left + right)
        return node.val + max(left, right)
    gain(root)
    return best


# 7. Камери бінарного дерева
def min_camera_cover(root: Optional[TreeNode]) -> int:
    NEEDS, HAS, COVERED = 0, 1, 2
    cams = 0

    def dfs(node: Optional[TreeNode]) -> int:
        nonlocal cams
        if node is None:
            return COVERED
        L = dfs(node.left)
        R = dfs(node.right)
        if L == NEEDS or R == NEEDS:
            cams += 1
            return HAS
        if L == HAS or R == HAS:
            return COVERED
        return NEEDS

    if dfs(root) == NEEDS:
        cams += 1
    return cams


# 8. Вертикальний обхід бінарного дерева
def vertical_traversal(root: Optional[TreeNode]) -> List[List[int]]:
    if root is None:
        return []
    col_map: Dict[int, List[Tuple[int, int]]] = defaultdict(list)
    q = deque([(root, 0, 0)])
    while q:
        node, row, col = q.popleft()
        col_map[col].append((row, node.val))
        if node.left:
            q.append((node.left, row + 1, col - 1))
        if node.right:
            q.append((node.right, row + 1, col + 1))
    res = []
    for col in sorted(col_map.keys()):
        col_map[col].sort(key=lambda x: (x[0], x[1]))
        res.append([v for _, v in col_map[col]])
    return res


# 9. Відновити дерево після попереднього обходу (Preorder Traversal)
def recover_from_preorder(traversal: str) -> Optional[TreeNode]:
    i = 0
    n = len(traversal)
    stack: List[Tuple[TreeNode, int]] = []

    while i < n:
        depth = 0
        while i < n and traversal[i] == "-":
            depth += 1
            i += 1

        val = 0
        while i < n and traversal[i].isdigit():
            val = val * 10 + (ord(traversal[i]) - 48)
            i += 1

        node = TreeNode(val)

        while stack and stack[-1][1] >= depth:
            stack.pop()

        if stack:
            parent = stack[-1][0]
            if parent.left is None:
                parent.left = node
            else:
                parent.right = node

        stack.append((node, depth))

    return stack[0][0] if stack else None
