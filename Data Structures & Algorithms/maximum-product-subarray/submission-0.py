class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        maxi = 1
        mini = 1
        for num in nums:
            mx = maxi * num
            mn = mini * num
            maxi = max(mx, mn, num)
            mini = min(mx, mn, num)
            res = max(res, maxi)

        return res
        