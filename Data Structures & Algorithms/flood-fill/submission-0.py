from collections import deque
class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        origColor = image[sr][sc]
        if origColor == color:
            return image
        def dfs(row, col):
            if row >= len(image) or col >= len(image[0]) or row < 0 or col < 0 or image[row][col] != origColor:
                return
            image[row][col] = color
            dfs(row + 1, col)
            dfs(row - 1, col)
            dfs(row, col + 1)
            dfs(row, col - 1)
        dfs(sr, sc)
        return image
