
class Solution(object):
    def minimumCost(self, nums, cost, k):
        n = len(nums)

        P = [0] * (n + 1)
        C = [0] * (n + 1)

        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        total = C[n]

        for j in range(1, n):
            for i in range(j):
                current = (
                    dp[i]
                    + P[j] * (C[j] - C[i])
                    + k * (total - C[j])
                )

                dp[j] = min(dp[j], current)

        ans = float('inf')

        for i in range(n):
            current = (
                dp[i]
                + P[n] * (C[n] - C[i])
                + k * total
            )

            ans = min(ans, current)

        return ans
