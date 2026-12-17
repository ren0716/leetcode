class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1
        longest = 0

        prefix = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                prefix[i] = prefix[i - 1] + 1

            longest = max(longest, prefix[i])

        suffix = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suffix[i] = suffix[i + 1] + 1

            longest = max(longest, suffix[i])

        if longest != n:
            longest += 1
        
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                longest = max(longest, prefix[i - 1] + suffix[i + 1] + 1)
            else:
                longest = max(longest, prefix[i] + 1, suffix[i] + 1)
            
        return longest

                
        