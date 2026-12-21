from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i, j, d):
            if i == n and j == m:
                return d == 0

            if i < n and s1[i].isdigit():
                val = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])
                    if dfs(k + 1, j, d + val):
                        return True
                return False

            if j < m and s2[j].isdigit():
                val = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    val = val * 10 + int(s2[k])
                    if dfs(i, k + 1, d - val):
                        return True
                return False

            if d > 0:
                return j < m and dfs(i, j + 1, d - 1)
            if d < 0:
                return i < n and dfs(i + 1, j, d + 1)
            if i < n and j < m and s1[i] == s2[j]:
                return dfs(i + 1, j + 1, 0)
            return False

        return dfs(0, 0, 0)