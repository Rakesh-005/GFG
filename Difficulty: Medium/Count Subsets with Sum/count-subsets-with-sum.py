#User function Template for python3
class Solution:
    def perfectSum(self, arr, target):
        # code here
        dp = [0] * (target + 1)
    
        dp[0] = 1  # Base case: There's one way to get sum 0 (empty subset)
    
        for num in sorted(arr):
            for j in range(target, num - 1, -1):
                dp[j] += dp[j - num]
    
        return dp[target]
        


