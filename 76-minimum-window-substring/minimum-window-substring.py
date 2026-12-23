class Solution:
    def minWindow(self, s: str, t: str) -> str:
        #keep expanding when req not met then shrink when met
        #O(s) traversal + O(t) req comparison
        shortest = float('inf')
        best_left = None
        best_right = None
        t_table = {}

        for char in t:
            t_table[char] = t_table.get(char, 0) + 1

        req = len(t_table)
        met = 0
        left = 0
        s_table = {}
        for right in range(len(s)):
            char = s[right]
            if char in t_table:
                s_table[char] = s_table.get(char, 0) + 1
                if s_table[char] == t_table[char]:
                    met += 1
            while req == met:
                curr = right - left + 1
                if curr < shortest:
                    shortest = curr
                    best_left = left
                    best_right = right
                rm = s[left]
                if rm in t_table:
                    s_table[rm] -= 1
                    if s_table[rm] < t_table[rm]:
                        met -= 1
                left += 1


        return s[best_left:best_right + 1] if best_left is not None else ''
        