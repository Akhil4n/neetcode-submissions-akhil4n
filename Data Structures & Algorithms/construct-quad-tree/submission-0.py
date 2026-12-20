"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def create_tree(sr, er, sc, ec):
            nonlocal grid
            quad_node = Node(val=grid[sr][sc])
            if sr == er and sc == ec:
                return quad_node
            seen = [0, 0]
            for r in range(sr, er):
                for c in range(sc, ec):
                    val = grid[r][c]
                    if seen[not val]:
                        quad_node.isLeaf = False
                        quad_node.topLeft = create_tree(sr, (sr + er) // 2, sc, (sc + ec) // 2)
                        quad_node.topRight = create_tree(sr, (sr + er) // 2, (sc + ec) // 2, ec)
                        quad_node.bottomLeft = create_tree((sr + er) // 2, er, sc, (sc + ec) // 2)
                        quad_node.bottomRight = create_tree((sr + er) // 2, er, (sc + ec) // 2, ec)
                        return quad_node
                    seen[val] = 1
            quad_node.isLeaf = True
            return quad_node
        rows, cols = len(grid), len(grid[0])
        return create_tree(0, rows, 0, cols)
                




            