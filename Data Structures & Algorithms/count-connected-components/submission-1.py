class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        res = 0
        visited = set()
        def dfs(node):
            nonlocal res
            if node in visited:
                return

            visited.add(node)

            for neighbour in adj[node]:
                dfs(neighbour)

        for i in range(n):
            if i not in visited:
                res += 1
                dfs(i)

        return res