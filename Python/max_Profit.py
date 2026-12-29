
class Solution(object):
    def maxProfit(self, n, edges, score):

        total = 1 << n

        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        dp = [-1] * total
        dp[0] = 0

        for mask in range(total):

            if dp[mask] == -1:
                continue

            position = bin(mask).count('1') + 1

            for node in range(n):

                bit = 1 << node

                if mask & bit:
                    continue

                if (pre[node] & mask) != pre[node]:
                    continue

                new_mask = mask | bit

                profit = dp[mask] + score[node] * position

                dp[new_mask] = max(
                    dp[new_mask],
                    profit
                )

        return dp[total - 1]
