class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:

        adj = defaultdict(list)
        for u,v,w in edges:
            adj[u].append((v,w))
        
        h = [(0,src)]
        shortest = {}
        while h:
            w, node = heapq.heappop(h)
            if node in shortest:
                continue
            shortest[node] = w
            for v,w1 in adj[node]:
                heapq.heappush(h, (w1+w, v))
        
        for i in range(n):
            shortest.setdefault(i, -1)
        
        return shortest