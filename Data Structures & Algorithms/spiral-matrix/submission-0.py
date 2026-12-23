class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        #active box
        top = 0
        bottom = len(matrix) - 1
        left = 0
        right = len(matrix[0]) - 1
        res = []
        while top <= bottom and left <= right:
            # wall 1
            for c in range(left, right + 1):
                res.append(matrix[top][c])
            top += 1
            # wall 2
            for r in range(top, bottom + 1):
                res.append(matrix[r][right])
            right -= 1
            if left > right or top > bottom:
                break
            # wall 3
            for c in range(right, left - 1, -1):
                res.append(matrix[bottom][c])
            bottom -= 1
            # wall 4
            for r in range(bottom, top - 1, -1):
                res.append(matrix[r][left])
            left += 1
        return res