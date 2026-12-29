class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        if len(text2) < len(text1):
            text1, text2 = text2, text1

        dp = [0] * (len(text1) + 1)

        for i in range(len(text2) - 1, -1, -1):
            prev = 0
            for j in range(len(text1) - 1, -1, -1):
                temp = dp[j]
                if text2[i] == text1[j]:
                    dp[j] = 1 + prev
                else:
                    dp[j] = max(dp[j], dp[j + 1])
                prev = temp

        return dp[0]

