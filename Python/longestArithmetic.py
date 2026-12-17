
class Solution:
    def longestArithmetic(self, nums):
        n = len(nums)

        left = [1] * n
        right = [1] * n

        for i in range(1, n):
            left[i] = 2
            if i >= 2:
                if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                    left[i] = left[i-1] + 1

        for i in range(n-2, -1, -1):
            right[i] = 2
            if i + 2 < n:
                if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                    right[i] = right[i+1] + 1

        # Change first or last element
        ans = max(left[n-2] + 1, right[1] + 1)

        # No replacement
        for i in range(n):
            ans = max(ans, left[i], right[i])

        # Change middle element
        for i in range(1, n-1):

            gap = nums[i+1] - nums[i-1]

            if gap % 2 == 0:
                d = gap // 2

                l = 1
                r = 1

                if i >= 2 and nums[i-1] - nums[i-2] == d:
                    l = left[i-1]

                if i+2 < n and nums[i+2] - nums[i+1] == d:
                    r = right[i+1]

                ans = max(ans, l + r + 1)

            ans = max(ans, left[i-1] + 1)
            ans = max(ans, right[i+1] + 1)

        return min(ans, n)
