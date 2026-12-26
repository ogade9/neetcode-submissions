class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row = len(matrix)
        col = len(matrix[0])
        left = 0
        right = col-1
        for i in range(row):
            for j in range(col):
                #middle = left + ((right-left)//2)
                if matrix[i][right] < target:
                    continue
                middle = left + ((right-left)//2)
                if matrix[i][middle] == target:
                    return True
                elif matrix[i][middle] > target:
                    right = middle - 1
                else:
                    left = middle + 1
        return False


                
                
