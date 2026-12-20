
class Solution(object):
    def subArrayRanges(self, nums):
        total = 0

        for i in range(len(nums)):
            maximum = nums[i]
            minimum = nums[i]

            for j in range(i, len(nums)):
                maximum = max(maximum, nums[j])
                minimum = min(minimum, nums[j])

                total += maximum - minimum

        return total
