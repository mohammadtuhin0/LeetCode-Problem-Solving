
class Solution(object):
    def minDeletion(self, s, k):

        # Step 1: Count frequency
        freq = {}

        for ch in s:
            if ch in freq:
                freq[ch] += 1
            else:
                freq[ch] = 1

        # Step 2: Sort frequencies
        values = sorted(freq.values())

        # Step 3: Calculate extra characters
        delete = 0

        while len(values) > k:
            delete += values.pop(0)

        return delete
