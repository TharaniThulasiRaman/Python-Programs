class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
 i = 0
j = 0
 while i < len(s) and j < len(t):
 next_char = chr((ord(s[i]) - ord('a') + 1) % 26 + ord('a'))
 if s[i] == t[j] or next_char == t[j]:
   i += 1
 j += 1
return i == len(s)
