class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        #restart when total < 0
        largest = nums[0]
        left = 0
        curr = 0
        for right in range(len(nums)):
            if curr < 0:
                curr = nums[right]
            else:
                curr += nums[right]
            largest = max(largest, curr)
        return largest
            

        
        