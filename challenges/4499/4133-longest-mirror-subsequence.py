'''
4133-longest-mirror-subsequence
'''

from functools import cache
from itertools import combinations
from math import comb

class Solution:
  def longestMirrorSubsequence(self, nums: list[int]) -> int:
    debug = False

    @cache
    def build(l: int, r: int) -> tuple:
      if l > r:
        return tuple()

      if l == r:
        return ((nums[l], ), ) 

      base = build(l, r-1) if r-1 >= l else tuple()
      curr = [set(vals) for vals in base]
      val = nums[r]
      if debug:
        print('start:', (l, r), nums[l:r+1], curr)

      curr.append(set())
      for i in range(len(curr)-2, -1, -1):
        for s in curr[i]:
          curr[i+1].add(s+val)

      curr[0].add(val)
      if debug:
        print('done >>>', curr)

      return tuple(tuple(vals) for vals in curr)

    n = len(nums)
    ans = 1

    def find_long(l0: list, r0: list) -> int:
      max_ln = 0
      for i in range(min(len(l0), len(r0))):
        if set(l0[i]) & set(r0[i]):
          max_ln = i+1

      return max_ln

    for i in range(n):
      # i as left end
      l0 = build(0, i)
      r0 = build(i+1, n-1)
      ans = max(ans, 2*find_long(l0, r0))
      
      if i == 0 or i == n-1:
        continue
      
      # i as mid
      l1 = build(0, i-1)
      ans = max(ans, 1+2*find_long(l1, r0))

    return ans

  def longestMirrorSubsequence(self, nums: list[int]) -> int:
    n = len(nums)

    def generate(a: list[int], k: int) -> list[int]:
      m = len(a)
      if k <= m-k:
        for c in combinations(a, k):
          yield sum(c)

      else:
        total = sum(a)
        for c in combinations(a, m - k):
          yield total - sum(c)

    def check(a: list[int], b: list[int], k: int) -> bool:
      a = sorted(a)
      b = sorted(b)

      alo, ahi = sum(a[:k]), sum(a[-k:])
      blo, bhi = sum(b[:k]), sum(b[-k:])

      if max(alo, blo) > min(ahi, bhi):
        return False

      if alo == blo or ahi == bhi:
        return True

      if alo == bhi or ahi == blo:
        return True

      if comb(len(a), k) > comb(len(b), k):
        a, b = b, a

      seen = set(generate(a, k))
      for s in generate(b, k):
        if s in seen:
          return True

      return False

    for length in range(n, 1, -1):
      k, odd = divmod(length, 2)
      positions = list(range(k, n-k-odd+1))
      positions.sort(key=lambda p: abs(2*p + odd - n))

      for p in positions:
        if check(nums[:p], nums[p+odd:], k):
          return length

    return 1
