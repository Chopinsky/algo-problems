'''
3938-maximum-path-intersection-sum-in-a-grid
'''


class Solution:
  def maxScore(self, grid: list[list[int]]) -> int:
    m = len(grid)
    n = len(grid[0])
    ans = -float('inf')

    for i in range(m):
      curr = grid[i][0]

      for j in range(1, n):
        val = grid[i][j]
        l0 = curr + val
        ans = max(ans, l0)

        # sole cell solution
        if 0 < i < m-1 and 0 < j < n-1:
          ans = max(ans, val)

        curr = max(val, l0)

    for j in range(n):
      curr = grid[0][j]

      for i in range(1, m):
        val = grid[i][j]
        l0 = curr + val
        ans = max(ans, l0)
        curr = max(val, l0)

    return ans
      