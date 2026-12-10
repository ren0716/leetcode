class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        #map number to pos for O(1) access
        #rmb to update entry after each op
        #total runtime is O(n)
        table = {n : pos for pos, n in enumerate(nums)}
        for op in operations:
            old = op[0]
            new = op[1]
            position = table[old]
            nums[position] = new
            del table[old]
            table[new] = position
        return nums 
        