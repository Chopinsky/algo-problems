'''
1201-ugly-numbers-iii
'''

from math import gcd


class Solution:
  def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
    def count(cap: int) -> int:
      l01  = a // gcd(a, b) * b
      l02  = a // gcd(a, c) * c
      l12  = b // gcd(b, c) * c
      l012 = l01 // gcd(l01, c) * c

      total = (cap // a + cap // b + cap // c \
              - cap // l01 - cap // l02 - cap // l12 \
              + cap // l012)
      
      # print('count:', cap, total)
      return total

    lo = min(a, b, c)
    hi = 2 * (10**9) + 1
    last = lo

    # first one
    if n == 1:
      return last

    while lo <= hi:
      mid = (lo + hi) // 2
      total = count(mid)
      if total < n:
        lo = mid + 1
      else:
        last = mid
        hi = mid - 1

    return last
