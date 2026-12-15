
class Solution:
    def findFarmland(self, land):
        m = len(land)
        n = len(land[0])

        result = []

        for i in range(m):
            for j in range(n):

                if land[i][j] == 1:

                    r2 = i
                    c2 = j

                    # Find bottom row
                    while r2 < m and land[r2][j] == 1:
                        r2 += 1

                    # Find right column
                    while c2 < n and land[i][c2] == 1:
                        c2 += 1

                    # Store coordinates
                    result.append([i, j, r2-1, c2-1])

                    # Mark visited cells
                    for r in range(i, r2):
                        for c in range(j, c2):
                            land[r][c] = 0

        return result
