class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        full = 0
        for i in range(len(nums) + 1):
            full ^= i

        missing = 0
        for num in nums:
            missing ^= num

        return full ^ missing
            