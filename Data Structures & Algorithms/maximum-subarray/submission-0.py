class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0]
        current_total = 0
        for num in nums:
            if current_total < 0:
                current_total = 0
            current_total += num
            res = max(res, current_total)

        return res
