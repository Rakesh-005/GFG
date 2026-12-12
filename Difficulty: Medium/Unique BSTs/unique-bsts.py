class Solution:
    def numTrees(self, n: int) -> int:
        # code here
        if n==0 or n==1:
            return 1
        dp=[0]*(n+1)
        dp[0]=1
        dp[1]=1
        for i in range(2,n+1):
            t=0
            for j in range(1,i+1):
                t+=dp[j-1]*dp[i-j]
            dp[i]=t
        return dp[n]