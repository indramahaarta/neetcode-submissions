class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:

        adj = {}
        for i in range(numCourses):
            adj[i] = []
        
        for u, v in prerequisites:
            adj[u].append(v)
        
        def bfs(u, v):
            q = deque([u])
            visited = set()
            while q:
                for _ in range(len(q)):
                    head = q.pop()
                    if head in visited:
                        continue
                    
                    visited.add(head)
                    
                    if head == v:
                        return True

                    for a in adj[head]:
                        q.append(a)

            return False

        ans = []
        for u, v in queries:
            ans.append(bfs(u, v))
        
        return ans
        