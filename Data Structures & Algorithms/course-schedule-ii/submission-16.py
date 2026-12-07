class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        prereq = {i: [] for i in range(numCourses)}

        for cor, pre in prerequisites:
            prereq[cor].append(pre)

        visit , cycle = set(), set()

        output = []

        def dfs(cor):

            if cor in cycle:
                return False

            if cor in visit:
                return True

            cycle.add(cor)
            for pre in prereq[cor]:
                if dfs(pre) == False:
                    return False

            cycle.remove(cor)
            visit.add(cor)
            output.append(cor)

        for cor in range(numCourses):
            if dfs(cor) == False:
                return []

        return output
        