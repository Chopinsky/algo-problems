'''
3411-maximum-subarray-with-equal-products
'''


def gcd(a: int, b: int) -> int:
  while b:
    a, b = b, a % b
  return a


def lcm(a: int, b: int) -> int:
  return a * b // gcd(a, b)


class Solution:
  def maxLength(self, nums: list[int]) -> int:
    n = len(nums)

    def prod_equiv(i: int) -> int:
      g = nums[i]
      l = nums[i]
      p = nums[i]
      ln = 1 if p == g*l else 0

      for k in range(i+1, n):
        val = nums[k]
        p *= val
        g = gcd(g, val)
        l = lcm(l, val)
        if p == g*l:
          ln = k-i+1

      return ln

    ln = 0
    for i in range(n):
      ln = max(ln, prod_equiv(i))

    return ln
