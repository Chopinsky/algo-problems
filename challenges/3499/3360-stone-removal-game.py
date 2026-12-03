'''
3360-stone-removal-game
'''


class Solution:
  def canAliceWin(self, n: int) -> bool:
    if n < 10:
      return False

    cnt = 10
    a_turn = True

    while n >= cnt and cnt > 0:
      n -= cnt
      cnt -= 1
      a_turn = not a_turn
      # print('turn:', n, cnt, a_turn)

    return not a_turn
        