class Solution:
	def isEulerCircuit(self, adj):
	    n = len(adj)
        visited = [False] * n
        s = []
        for u in range(n):
            if adj[u]:
                s.append(u)
                break
        while s:
            u = s.pop()
            if visited[u]:
                continue
            visited[u] = True
            s.extend(adj[u])
        # Check if all disconnected vertices have no edges
        if not all(visited[u] or len(adj[u]) == 0 for u in range(n)):
            return 0
        odd_vertices = sum(1 for a in adj if len(a) % 2 == 1)
        if odd_vertices == 0:
            return 2
        elif odd_vertices == 2:
            return 1
        else:
            return 0