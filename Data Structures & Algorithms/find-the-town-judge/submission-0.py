class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        adj = {}
        tar = {}
        for i in range(1, n+1):
            adj[i] = []
            tar[i] = []

        for x, y in trust:
            adj[x].append(y)
            tar[y].append(x)
        
        candidate = -1
        for source in adj:
            if len(adj[source]) == 0 and len(tar[source]) == n - 1:
                if candidate != -1:
                    return -1
                
                candidate = source
                
        
        return candidate


        