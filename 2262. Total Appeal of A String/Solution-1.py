class Solution:
    def appealSum(self, s: str) -> int:
        last_seen = {}
        n = len(s)
        total_appeal = 0
        for i in range(n):
            prev = last_seen.get(s[i], -1)
            left_choices = i - prev
            right_choices = n - i
            total_appeal += left_choices * right_choices
            last_seen[s[i]] = i
        return total_appeal
