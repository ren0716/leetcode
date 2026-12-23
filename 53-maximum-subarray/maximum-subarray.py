class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        #restart when total < 0
        largest = nums[0]
        curr = 0
        for num in nums:
            if curr < 0:
                curr = num
            else:
                curr += num
            largest = max(largest, curr)
        return largest
            

        
        