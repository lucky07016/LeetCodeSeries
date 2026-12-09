from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        ok = defaultdict(set)
        for old, new in mappings:
            ok[old].add(new)

        n, m = len(s), len(sub)
        for i in range(n - m + 1):
            for j in range(m):
                a = s[i + j]
                b = sub[j]
                if a != b and a not in ok[b]:
                    break
            else:
                return True
        return False