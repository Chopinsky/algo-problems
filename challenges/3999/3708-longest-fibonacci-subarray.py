'''
3708-longest-fibonacci-subarray
'''

class Solution:
  def longestSubarray(self, nums: list[int]) -> int:
    ans = 2
    n = len(nums)
    i = 1

    while i < n:
      s = i-1
      while i+1 < n and nums[i-1]+nums[i] == nums[i+1]:
        i += 1

      ans = max(ans, i-s+1)
      # print('iter:', (s, i))

      # no advance, move on
      if s == i-1:
        i += 1

    return ans
        