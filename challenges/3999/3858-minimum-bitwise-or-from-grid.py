'''
3858-minimum-bitwise-or-from-grid
'''

from typing import List


class Solution:
  def minimumOR(self, grid: List[List[int]]) -> int:
    m = len(grid)
    n = len(grid[0])
    res = 0
    cur = [set(grid[i]) for i in range(m)]
    nxt = [] 
    # print('init:', cur)
    debug = False

    for shift in range(20, -1, -1):
      mask = 1 << shift
      exclude = True
      if debug:
        print('start:', (mask, shift), cur)

      for r in cur:
        nr = set(val for val in r if val&mask == 0)
        if debug:
          print('test:', nr, r)

        if not nr:
          # can't exclude this bit from the final value
          res |= mask
          nxt.append(r)
          exclude = False
        else:
          # can exclude this bit
          nxt.append(nr)

      if exclude: 
        cur, nxt = nxt, cur

      nxt.clear()

    return res
