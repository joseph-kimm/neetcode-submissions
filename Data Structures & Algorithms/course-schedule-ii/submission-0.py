class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        graph = dict()
        for i in range(numCourses):
            graph[i] = []

        indegree = [0] * numCourses

        for a,b in prerequisites:
            graph[b].append(a)
            indegree[a] += 1

        queue = collections.deque()
        order = []

        for i in range(numCourses):

            if indegree[i] == 0:
                queue.append(i)
                order.append(i)

        while queue:

            c = queue.popleft()

            for nex in graph[c]:
                indegree[nex] -= 1

                if indegree[nex] == 0:
                    queue.append(nex)
                    order.append(nex)

        if len(order) == numCourses:
            return order

        else:
            return []


