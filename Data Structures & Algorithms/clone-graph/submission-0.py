"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        copies = {}

        def dfs(node): # return cloned node, neighbors should be connected
            if node in copies:
                return copies[node]; # cloned node already exists, return it

            clone = Node(node.val)
            copies[node] = clone

            # connect the cloned node's neighbors
            for neighbor in node.neighbors:
                clone.neighbors.append(dfs(neighbor))
            
            return clone
        
        if not node:
            return None

        return dfs(node)