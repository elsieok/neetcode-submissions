class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {i: [] for i in range(numCourses)}
        for pr in prerequisites:
            if pr[1] in adj:
                adj[pr[1]].append(pr[0])
            else:
                adj[pr[1]] = [pr[0]]

        def isCyclic(d):
            V = numCourses
            inDegree = [0] * numCourses
            q = deque()
            visited = 0

            for u in range(V):
                for v in d[u]:
                    inDegree[v] += 1
            
            for u in range(V):
                if inDegree[u] == 0:
                    q.append(u)

            while q:
                u = q.popleft()
                visited += 1

                for v in d[u]:
                    inDegree[v] -= 1
                    if inDegree[v] == 0:
                        q.append(v)

            return visited != V

        return not isCyclic(adj)
