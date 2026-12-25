"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        nmap = {}
        def dfs(node):
            if node in nmap:
                return nmap[node]
            
            new_node = Node(node.val)
            nmap[node] = new_node
            
            for neighbor in node.neighbors:
                nmap[node].neighbors.append(dfs(neighbor))
            return nmap[node]

        return dfs(node)
