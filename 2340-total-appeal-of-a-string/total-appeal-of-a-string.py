class Solution:
    def appealSum(self, s: str) -> int:
        last_seen = [-1] * 26
        total = 0
        for pos, char in enumerate(s):
            idx = ord(char) - ord('a')
            last_seen[idx] = pos
            for last in last_seen:
                if last == -1:
                    continue
                total += (last + 1)
        return total 

        