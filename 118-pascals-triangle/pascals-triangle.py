class Solution(object):
    def generate(self, numRows):
        """
        :type numRows: int
        :rtype: List[List[int]]
        """
        result = []
        for i in range(numRows):
            row = [1]
            for j in range(1,i):
                val = result[i-1][j-1]+result[i-1][j]
                row.append(val)
            if i>0:
                row.append(1)
            result.append(row)
        return result