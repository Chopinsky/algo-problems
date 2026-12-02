'''
3947-maximum-number-of-items-from-sale-ii
'''

from collections import Counter
from functools import cache
from heapq import heappush, heappop


class Solution:
  def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
    fs = Counter(f for f, _ in items)
    hi = max(fs)
    base = min(p for _, p in items)
    gains = []
    cand = []

    @cache
    def get_extra(f: int) -> int:
      if f == 1:
        return len(items) - 1

      if f == 2:
        return sum(c0 for f0, c0 in fs.items() if f0%2 == 0) - 1

      if f == 3:
        return sum(c0 for f0, c0 in fs.items() if f0%3 == 0) - 1

      curr = f
      cnt = 0
      while curr <= hi:
        if curr in fs:
          cnt += fs[curr]

        # exclude self
        if curr == f:
          cnt -= 1

        curr += f

      return cnt

    for i, [f, p] in enumerate(items):
      gains.append(get_extra(f))
      g = gains[-1]
      pu = p / 2.0

      if g > 0 and pu < base:
        heappush(cand, (pu, i))

    # print('init:', base, gains, cand)
    total = 0

    while budget > 0 and cand:
      _, i = heappop(cand)
      _, p = items[i]
      pairs = min(budget//p, gains[i])
      if pairs > 0:
        budget -= p * pairs
        total += 2 * pairs

    if budget > 0:
      total += budget // base
    
    return total
