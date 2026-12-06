'''
4137-sort-array-using-prefix-reversals-ii
'''

from functools import cache
from heapq import heappop, heappush


class Solution:
  def sortArray(self, nums: list[int], pre: list[int], cost: list[int]) -> int:
    n = len(nums)
    u = ''.join(str(val) for val in nums)
    t = ''.join(str(val) for val in list(range(n)))
    if u == t:
      return 0

    g = {u:0}
    cand = [(0, u)]

    @cache
    def rev(s: str, ln: int) -> str:
      front = s[:ln]
      tail = s[ln:]
      return front[::-1] + tail

    @cache
    def get_adj(u: str) -> tuple:
      adj = []
      for ln, c in zip(pre, cost):
        v = rev(u, ln)
        adj.append((v, c))

      return tuple(adj)

    while cand:
      base, u = heappop(cand)
      if u == t:
        break

      # better solution exists
      if g[u] < base:
        continue

      for v, c in get_adj(u):
        nxt = base + c
        if v in g and g[v] <= nxt:
          continue

        g[v] = nxt
        heappush(cand, (nxt, v))

    return g.get(t, -1)
