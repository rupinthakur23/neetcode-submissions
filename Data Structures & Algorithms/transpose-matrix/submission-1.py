class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(matrix), len(matrix[0])
        result = [[0] * ROWS for i in range(COLS)]
        print(result)

        for i in range(COLS):
            for j in range(ROWS):
                result[i][j] = matrix[j][i]
        
        return result
