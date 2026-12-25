import string
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        chars = set()
        adj = {}
        indegree = {}
        for word in words:
            for char in word:
                chars.add(char)
                if char not in adj:
                    adj[char] = set()
                    indegree[char] = 0

        for i in range(len(words) - 1):
            first = words[i]
            second = words[i+1]
            if len(first) > len(second) and first.startswith(second):
                return ""
            for j in range(min(len(first), len(second))):
                if first[j] != second[j]:
                    if second[j] not in adj[first[j]]:
                        adj[first[j]].add(second[j])
                        indegree[second[j]] += 1
                    break

        q = deque()

        for char in chars:
            if indegree[char] == 0:
                q.append(char)
    
        res = ""

        while q:
            curr = q.popleft()
            res += curr

            for neighbor in adj[curr]:
                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    q.append(neighbor)

        if len(res) != len(chars):
            return ""

        return res