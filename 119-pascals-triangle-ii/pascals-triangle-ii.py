class Solution(object):
    def getRow(self, rowIndex):
        result = []

        for i in range(rowIndex + 1):
            row = [1]

            for j in range(1, i):
                val = result[i-1][j-1] + result[i-1][j]
                row.append(val)

            if i > 0:
                row.append(1)

            result.append(row)

        return result[-1]