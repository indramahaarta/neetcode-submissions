class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.prefix_sum = matrix

        for i in range(len(self.prefix_sum)):
            for j in range(len(self.prefix_sum[i])):
                self.prefix_sum[i][j] += 0 if j == 0 else self.prefix_sum[i][j-1]
        
        for i in range(len(self.prefix_sum)):
            for j in range(len(self.prefix_sum[i])):
                self.prefix_sum[i][j] += 0 if i == 0 else self.prefix_sum[i-1][j]
        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        total = self.prefix_sum[row2][col2]
        if row1 > 0 and col1 > 0:
            total += self.prefix_sum[row1-1][col1-1]
        
        if row1 > 0:
            total -= self.prefix_sum[row1-1][col2]
        
        if col1 > 0:
            total -= self.prefix_sum[row2][col1-1]
        
        return total



# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)