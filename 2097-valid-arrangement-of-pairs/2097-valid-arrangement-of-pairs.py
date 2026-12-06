from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(list)
        diff = defaultdict(int)

        for a, b in pairs:
            graph[a].append(b)
            diff[a] += 1
            diff[b] -= 1

        start = pairs[0][0]
        for node, d in diff.items():
            if d == 1:
                start = node
                break

        stack = [start]
        path = []
        while stack:
            u = stack[-1]
            if graph[u]:
                stack.append(graph[u].pop())
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]