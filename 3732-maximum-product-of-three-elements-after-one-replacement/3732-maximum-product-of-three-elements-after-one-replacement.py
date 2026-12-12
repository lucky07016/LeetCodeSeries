class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        m1 = m2 = 0
        for x in nums:
            x = abs(x)
            if x > m1:
                m1, m2 = x, m1
            elif x > m2:
                m2 = x
        return 10**5 * m1 * m2