'''
4128-weighted-range-sum-queries
'''


class Solution:
  def rangeWeightedSum(self, nums: list[int], queries: list[list[int]]) -> list[int]:
    n = len(nums)
    pf = [0] * (n+1)
    wt = [0] * (n+1)

    def update(arr: list[int], i: int, d: int):
      i += 1
      while i < len(arr):
        arr[i] += d
        i += i & -i

    def query(arr: list[int], i: int) -> int:
      res = 0
      i += 1

      while i > 0:
        res += arr[i]
        i -= i & -i

      return res

    def range_query(arr: list[int], l: int, r: int) -> int:
      rval = query(arr, r)
      lval = query(arr, l-1) if l > 0 else 0
      return rval - lval

    for i, val in enumerate(nums):
      update(pf, i, val)
      update(wt, i, (i+1)*val)
      # print('init-iter:', (i, val), query(pf, i), query(wt, i))

    ans = []
    for t, v0, v1 in queries:
      if t == 1:
        diff = v1 - nums[v0]
        nums[v0] = v1
        update(pf, v0, diff)
        update(wt, v0, (v0+1)*diff)
        # print('update:', (v0, v1), diff)
      else:
        p = range_query(pf, v0, v1)
        w = range_query(wt, v0, v1)
        ans.append(w - v0*p)
        # print('q:', (v0, v1), nums[v0:v1+1], p, w)

    return ans
