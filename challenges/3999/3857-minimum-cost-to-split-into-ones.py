'''
3857-minimum-cost-to-split-into-ones
'''

from functools import cache


class Solution:
  def minCost(self, n: int) -> int:
    @cache
    def dp(val: int) -> int:
      if val == 1:
        return 0

      if val == 2:
        return 1

      a = val // 2
      b = val - a

      return a*b + dp(a) + dp(b)

    return dp(n)
