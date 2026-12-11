class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        INF = n + 1

        pre = [INF] * (m + 1)
        pre[0] = 0
        j = 0
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1
            if j == n:
                break
            j += 1
            pre[i + 1] = j

        suf = [-1] * (m + 1)
        suf[m] = n
        j = n
        for i in range(m - 1, -1, -1):
            j -= 1
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suf[i] = j

        for k in range(m):
            if pre[k] < suf[k + 1]:
                return True
        return False