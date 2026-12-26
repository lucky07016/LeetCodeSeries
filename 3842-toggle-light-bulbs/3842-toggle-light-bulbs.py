from collections import Counter

class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        cnt = Counter(bulbs)
        return sorted(x for x, c in cnt.items() if c % 2 == 1)