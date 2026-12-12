
class Solution:
    def isInterleave(self, s1, s2, s3):

        m = len(s1)
        n = len(s2)

        # Step 1: Check lengths
        if m + n != len(s3):
            return False

        # Step 2: Create DP table
        dp = [[False] * (n + 1) for _ in range(m + 1)]

        # Step 3: Starting condition
        dp[0][0] = True

        # Step 4: Fill the DP table
        for i in range(m + 1):
            for j in range(n + 1):

                if i > 0 and s1[i-1] == s3[i+j-1]:
                    dp[i][j] = dp[i][j] or dp[i-1][j]

                if j > 0 and s2[j-1] == s3[i+j-1]:
                    dp[i][j] = dp[i][j] or dp[i][j-1]

        # Step 5: Final answer
        return dp[m][n]
