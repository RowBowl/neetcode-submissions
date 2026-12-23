class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # switch cells while keeping diagonals in place
        for i in range(len(matrix)):# rows
            for j in range(i+1, len(matrix)): # columns
                if i != j:
                    temp = matrix[j][i]
                    matrix[j][i] = matrix[i][j]
                    matrix[i][j] = temp
        # reverse rows
        for i in range(len(matrix)):# rows
            matrix[i] = matrix[i][::-1]
        print(matrix)
