from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        str_count = Counter(list(s))
        if len(str_count) <= k:
            return 0
        freqs = sorted(str_count.values())
        total = 0
        for i, value in enumerate(freqs):
            if i + 1 <= len(str_count) - k:
                total += value
                continue
            break
        return total
