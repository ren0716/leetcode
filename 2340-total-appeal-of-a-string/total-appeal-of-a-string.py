class Solution:
    def appealSum(self, s: str) -> int:
        last_seen = [-1] * 26
        ending_appeal = 0
        total = 0

        for pos, char in enumerate(s):
            idx = ord(char) - ord('a')
            ending_appeal += pos - last_seen[idx]
            last_seen[idx] = pos
            total += ending_appeal

        return total