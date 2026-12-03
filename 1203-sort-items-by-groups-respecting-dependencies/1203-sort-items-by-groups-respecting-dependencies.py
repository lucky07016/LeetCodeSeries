from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        itemGraph = [[] for _ in range(n)]
        itemIn = [0] * n
        groupGraph = [[] for _ in range(m)]
        groupIn = [0] * m

        for i in range(n):
            for b in beforeItems[i]:
                itemGraph[b].append(i)
                itemIn[i] += 1
                if group[b] != group[i]:
                    groupGraph[group[b]].append(group[i])
                    groupIn[group[i]] += 1

        def topo(size, graph, indeg):
            q = deque(i for i in range(size) if indeg[i] == 0)
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in graph[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == size else []

        itemOrder = topo(n, itemGraph, itemIn)
        groupOrder = topo(m, groupGraph, groupIn)
        if not itemOrder or not groupOrder:
            return []

        byGroup = defaultdict(list)
        for i in itemOrder:
            byGroup[group[i]].append(i)

        res = []
        for g in groupOrder:
            res.extend(byGroup[g])
        return res