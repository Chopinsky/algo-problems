'''
There are n items each belonging to zero or one of m groups where group[i] is the group that the i-th item belongs to and it's equal to -1 if the i-th item belongs to no group. The items and the groups are zero indexed. A group can have no item belonging to it.

Return a sorted list of the items such that:

The items that belong to the same group are next to each other in the sorted list.
There are some relations between these items where beforeItems[i] is a list containing all the items that should come before the i-th item in the sorted array (to the left of the i-th item).
Return any solution if there is more than one solution and return an empty list if there is no solution.

Example 1:

Input: n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3,6],[],[],[]]
Output: [6,3,4,1,5,2,0,7]

Example 2:

Input: n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3],[],[4],[]]
Output: []
Explanation: This is the same as example 1 except that 4 needs to be before 6 in the sorted list.

Constraints:

1 <= m <= n <= 3 * 10^4
group.length == beforeItems.length == n
-1 <= group[i] <= m - 1
0 <= beforeItems[i].length <= n - 1
0 <= beforeItems[i][j] <= n - 1
i != beforeItems[i][j]
beforeItems[i] does not contain duplicates elements.
'''


from typing import List
from collections import defaultdict


class Solution:
  def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
    g_item = [[] for _ in range(m)]
    ch = [[] for _ in range(n)]
    ch_g = [set() for _ in range(n)]
    pre = [0] * n
    pre_g = [0] * m
    cand = []
    cand_g = []
    seen = set()
    debug = False

    for i, gi in enumerate(group):
      if gi >= 0:
        g_item[gi].append(i)

      b = beforeItems[i]
      if not b and gi == -1:
        cand.append(i)

      for j in b:
        pre[i] += 1
        ch[j].append(i)
        gj = group[j]

        if gi != gj and gi >= 0:
          pre_g[gi] += 1
          if debug:
            print('group dep:', (i, j), (gi, gj))
        
        # if gi not in ch_g[gj]:
        #   ch_g[gj].add(gi)

    for gi, cnt in enumerate(pre_g):
      if not g_item[gi]:
        # empty group, skip
        continue

      if cnt == 0:
        # no external dependency:
        cand_g.append(gi)

    ans = []
    if debug:
      print('init:', g_item, ch, pre, pre_g)
      print('cand:', cand, cand_g)

    def add_item(i: int) -> list:
      freed = []
      if i in seen:
        return freed

      ans.append(i)
      seen.add(i)
      gi = group[i]

      for j in ch[i]:
        pre[j] -= 1
        gj = group[j]
        if gj < 0:
          if pre[j] == 0:
            # no group, just enqueue
            cand.append(j)

          continue
        
        if gi == gj and pre[j] == 0:
          freed.append(j)

        if gj != gi:
          pre_g[gj] -= 1
          if not pre_g[gj]:
            cand_g.append(gj)

      if debug:
        print('freed:', i, freed)

      return freed

    def add_group(gi: int) -> bool:
      lst = [i for i in g_item[gi] if pre[i] == 0]
      added = 0

      while lst:
        i = lst.pop()
        lst.extend(add_item(i))
        added += 1

      if debug:
        print('add group:', gi, pre_g)

      return added == len(g_item[gi])

    while cand or cand_g:
      if cand:
        add_item(cand.pop())
        continue

      if cand_g:
        if not add_group(cand_g.pop()):
          break

    if debug:
      print('fin:', ans)

    return [] if len(ans) != n else ans

  def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
    groups = defaultdict(list)
    free = set()
    
    for i, g in enumerate(group):
      if g == -1:
        free.add(i)
      else:
        groups[g].append(i)
    
    dep_cnt = defaultdict(int)
    gdep_cnt = defaultdict(set)
    
    remove = defaultdict(set)
    gremove = defaultdict(set)
    
    for u, lst in enumerate(beforeItems):
      dep_cnt[u] = len(lst)
      g = group[u]
      
      for v in lst:
        remove[v].add(u)
        
        # external group dependency
        if g != group[v]:
          gdep_cnt[g].add(v)
          gremove[v].add(g)
    
    # print('init setting:', groups, gdep_cnt, dep_cnt, remove, gremove)
    ans = []
    cand_groups = set()
    
    def update(u, cand):
      ans.append(u)
      
      for v in remove[u]:
        dep_cnt[v] -= 1
        if not dep_cnt[v] and (group[u] == group[v]):
          cand.append(v)
        
      for gv in gremove[u]:
        gdep_cnt[gv].discard(u)
        if not gdep_cnt[gv]:
          cand_groups.add(gv)

    def update_group(items):
      cand = []
      for u in items:
        if dep_cnt[u] == 0:
          cand.append(u)
          
      while cand:
        u = cand.pop()
        update(u, cand)
      
    for i in free:
      if dep_cnt[i] == 0:
        update(i, [])
    
    for i in ans:
      free.discard(i)
      
    for i in range(m):
      if len(gdep_cnt[i]) > 0:
        continue
        
      cand_groups.add(i)
    
    # print('init:', ans, cand_groups)
    while cand_groups:
      g = cand_groups.pop()
      items = groups.pop(g, None)
      if not items:
        continue
        
      update_group(items)
    
    update_group(list(free))
      
    # print('fin:', ans, dep_cnt)
    return ans if len(ans) == n else []
