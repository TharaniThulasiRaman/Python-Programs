
class Solution(object):
    def lengthOfLongestSubstring(self, s):
        seen = ""
        max_length = 0

        for ch in s:
            if ch in seen:
                seen = seen[seen.index(ch) + 1:]

            seen += ch

            max_length = max(max_length, len(seen))

        return max_length
