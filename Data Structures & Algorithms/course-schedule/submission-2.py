class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        graph = dict()
        for i in range(numCourses):
            graph[i] = []

        for a,b in prerequisites:
            graph[a].append(b)

        path = set()
        def dfs(c):

            # circular
            if c in path:
                return False

            # can be accessed
            if len(graph[c]) == 0:
                return True

            path.add(c)

            for pre in graph[c]:
                
                if not dfs(pre):
                    return False

            path.remove(c)

            # memoization bc we know that we can access it
            graph[c] = []

            return True

        for i in range(numCourses):
            if not dfs(i):
                return False

        return True

            
        