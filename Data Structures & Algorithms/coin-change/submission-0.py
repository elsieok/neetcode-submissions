class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0

        dp = [10001] * (amount + 1)
        dp[0] = 0

        for i in range(len(dp)):
            for coin in coins:
                toMake = i - coin
                if toMake < 0:
                    continue
                if toMake == 0:
                    dp[i] = 1
                else:
                    dp[i] = min(dp[i], 1 + dp[toMake])

        return dp[amount] if dp[amount] != 10001 else -1
