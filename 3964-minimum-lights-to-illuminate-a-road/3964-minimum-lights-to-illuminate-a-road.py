class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)
                diff[l] += 1
                diff[r + 1] -= 1

        ans = 0
        cur = 0
        run = 0
        for i in range(n):
            cur += diff[i]
            if cur == 0:
                run += 1
            else:
                ans += (run + 2) // 3
                run = 0
        ans += (run + 2) // 3

        return ans