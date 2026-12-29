class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        full = 1 << n
        dp = [-1] * full
        dp[0] = 0

        for mask in range(full):
            if dp[mask] < 0:
                continue
            pos = bin(mask).count("1") + 1
            for i in range(n):
                if mask >> i & 1:
                    continue
                if pre[i] & mask != pre[i]:
                    continue
                nxt = mask | (1 << i)
                val = dp[mask] + score[i] * pos
                if val > dp[nxt]:
                    dp[nxt] = val

        return dp[full - 1]