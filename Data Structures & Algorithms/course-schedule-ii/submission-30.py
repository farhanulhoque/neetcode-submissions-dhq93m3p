class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        adj = {i: [] for i in range(numCourses)}

        indegree = [0] * numCourses
        for crs, prereq in prerequisites:
            adj[prereq].append(crs)
            indegree[crs] += 1
        
        q = deque()
        for crs in range(numCourses):
            if indegree[crs] == 0:
                q.append(crs)
        
        result = []

        while q:
            crs = q.popleft()
            result.append(crs)

            for nxt in adj[crs]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    q.append(nxt)
        
        return result if len(result) == numCourses else []
