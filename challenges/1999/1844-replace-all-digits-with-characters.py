'''
1844-replace-all-digits-with-characters
'''


class Solution:
  def replaceDigits(self, s: str) -> str:
    arr = list(s)
    n = len(arr)
    
    for i in range(1, n, 2):
      ch = ord(arr[i-1])
      arr[i] = chr(ch + int(arr[i]))
        
    return ''.join(arr)
