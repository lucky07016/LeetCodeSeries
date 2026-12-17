class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        f = [1] * n
        g = [1] * n
        f[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                f[i] = f[i - 1] + 1
            else:
                f[i] = 2

        g[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                g[i] = g[i + 1] + 1
            else:
                g[i] = 2

        ans = max(f)
        for i in range(n):
            if i > 0:
                ans = max(ans, f[i - 1] + 1)
            if i < n - 1:
                ans = max(ans, g[i + 1] + 1)
            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]
                if diff % 2 == 0:
                    d = diff // 2
                    left = 1
                    if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                        left = f[i - 1]
                    right = 1
                    if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                        right = g[i + 1]
                    ans = max(ans, left + 1 + right)

        return ans