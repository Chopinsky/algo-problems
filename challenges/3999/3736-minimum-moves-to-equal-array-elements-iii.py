'''
3736-minimum-moves-to-equal-array-elements-iii
'''


class Solution:
  def minMoves(self, nums: list[int]) -> int:
    top = max(nums)
    return sum(top-val for val in nums)
        