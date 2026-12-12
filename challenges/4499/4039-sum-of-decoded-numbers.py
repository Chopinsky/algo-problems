'''
4039-sum-of-decoded-numbers
'''


class Solution:
  def sumDecoded(self, nums: list[int]) -> int:
    mod = 10**9 + 7
    res = 0

    def calc(val: int) -> int:
      w = val % 10
      d = str(val//10)
      x = int(d[:w] or '0')
      y = int(d[w:] or '0')
      # print('decode:', val, (w, d), (x, y))
      return pow(x, y, mod)

    for val in nums:
      res = (res + calc(val)) % mod

    return res
        