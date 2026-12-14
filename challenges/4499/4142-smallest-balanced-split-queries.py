'''
4142-smallest-balanced-split-queries
'''

from functools import cache


class Solution:
  def balancedSplits(self, s: str, queries: list[str]) -> list[int]:
    pos = [None for _ in range(26)]
    n = len(s)
    INF = float('inf')
    debug = False

    for i, ch in enumerate(s):
      idx = ord(ch) - ord('a')
      if pos[idx] is None:
        pos[idx] = [i, i]
      else:
        pos[idx][1] = i

    @cache
    def split(l: int, r: int, p: int) -> bool:
      if p < 0 or p >= n:
        return False

      lc = 0
      rc = 0

      for i in range(26):
        if i < l or i > r or not pos[i]:
          continue

        p0, p1 = pos[i]
        if p0 <= p:
          lc += 1

        if p1 > p:
          rc += 1

      if debug:
        print('split:', (l, r), p, (lc, rc))

      return lc == rc

    def cnt(l: int, r: int) -> int:
      res = INF
      seen = False

      for i in range(26):
        if i < l or i > r or not pos[i]:
          continue

        p0, p1 = pos[i]
        seen = True
        if debug:
          print('iter:', i, (l, r), pos[i])

        if split(l, r, p0-1):
          res = min(res, p0-1)
          continue

        if split(l, r, p0):
          res = min(res, p0)
          continue

        if split(l, r, p1-1):
          res = min(res, p1-1)
          continue

        if split(l, r, p1):
          res = min(res, p1)
          continue

      if not seen:
        return 0

      return res if res < INF else -1

    ans = []
    if debug:
      print('init:', pos)

    for q in queries:
      l = ord(q[0]) - ord('a')
      r = ord(q[1]) - ord('a')
      ans.append(cnt(l, r))

    return ans
