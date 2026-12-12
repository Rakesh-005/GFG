class Solution:
    def minCoins(self, coins: list[int], sum: int) -> int:

        # coins = [c_1, c_2, ..., c_n]
        # f(i,k) = minimum number of coins from [c_1, ..., c_i] that add up to k
        # recursive relation: f(i,k) = min(f(i+1,k), 1 + f(i,k-c_i))
        # base cases: f(i,0) = 0, f(n+1,k) = inf, f(i,k) = inf for k < 0
        # want to find f(1,sum)
        # optimized bottom-up approach

        from math import inf

        # initialization
        dp = [0] + [inf] * sum

        for c in coins:
            for k in range(1, sum+1):
                if k-c >= 0:
                    dp[k] = min(dp[k], 1 + dp[k-c])

        res = dp[sum]

        return res if res != inf else -1