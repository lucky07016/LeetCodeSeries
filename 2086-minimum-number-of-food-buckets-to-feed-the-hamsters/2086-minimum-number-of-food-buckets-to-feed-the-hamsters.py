class Solution:
    def minimumBuckets(self, hamsterHouse: str) -> int:
        s = list(hamsterHouse)
        n = len(s)
        ans = 0

        for i in range(n):
            if s[i] != 'H':
                continue
            if i > 0 and s[i - 1] == 'B':
                continue
            if i + 1 < n and s[i + 1] == '.':
                s[i + 1] = 'B'
                ans += 1
            elif i > 0 and s[i - 1] == '.':
                s[i - 1] = 'B'
                ans += 1
            else:
                return -1

        return ans