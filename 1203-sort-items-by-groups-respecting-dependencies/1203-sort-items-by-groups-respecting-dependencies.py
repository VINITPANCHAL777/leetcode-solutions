
from collections import defaultdict, deque

class Solution(object):
    def sortItems(self, n, m, group, beforeItems):

        # Assign unique groups to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs
        groupGraph = defaultdict(list)
        itemGraph = defaultdict(list)

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        # Build dependency graphs
        for i in range(n):
            for prev in beforeItems[i]:

                if group[prev] == group[i]:
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1

                else:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Topological Sort using BFS (Kahn's Algorithm)
        def topoSort(graph, indegree, nodes):

            q = deque(
                [x for x in nodes if indegree[x] == 0]
            )

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            return result

        # Step 1: Sort all groups
        groupOrder = topoSort(
            groupGraph,
            groupIndegree,
            range(m)
        )

        if len(groupOrder) != m:
            return []

        # Step 2: Collect items group-wise
        groups = defaultdict(list)

        for i in range(n):
            groups[group[i]].append(i)

        # Step 3: Sort items inside each group
        ans = []

        for g in groupOrder:

            items = groups[g]

            sortedItems = topoSort(
                itemGraph,
                itemIndegree,
                items
            )

            # Check cycle, not whether result is empty
            if len(sortedItems) != len(items):
                return []

            ans.extend(sortedItems)

        return ans
