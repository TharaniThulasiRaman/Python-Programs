
class Solution(object):
    def myAtoi(self, s):
        i = 0
        sign = 1
        num = 0

        INT_MAX = 2**31 - 1
        INT_MIN = -2**31
        while i < len(s) and s[i] == ' ':
            i += 1
        if i < len(s) and s[i] == '-':
            sign = -1
            i += 1
        elif i < len(s) and s[i] == '+':
            i += 1
        while i < len(s) and s[i] >= '0' and s[i] <= '9':
            digit = ord(s[i]) - ord('0')
            num = num * 10 + digit
            i += 1
        num = num * sign
        if num > INT_MAX:
            return INT_MAX
        if num < INT_MIN:
            return INT_MIN

        return num
