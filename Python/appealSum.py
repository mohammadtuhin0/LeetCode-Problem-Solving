
class Solution(object):
    def appealSum(self, s):
        last = [-1] * 26

        dp = 0
        answer = 0

        for i in range(len(s)):

            index = ord(s[i]) - ord('a')

            dp += i - last[index]

            last[index] = i

            answer += dp

        return answer
