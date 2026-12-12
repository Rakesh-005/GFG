class Solution:
    def palPartition(self, s):
        n = len(s)

        # Step 1: Precompute palindrome substrings
        palindrome = [[False] * n for _ in range(n)]

        for i in range(n - 1, -1, -1):
            for j in range(i, n):

                if s[i] == s[j] and (
                    j - i <= 1 or palindrome[i + 1][j - 1]
                ):
                    palindrome[i][j] = True

        # Step 2: DP for minimum cuts
        dp = [float('inf')] * (n + 1)

        dp[0] = -1

        for i in range(1, n + 1):
            for j in range(i):

                if palindrome[j][i - 1]:
                    dp[i] = min(dp[i], dp[j] + 1)

        return dp[n]