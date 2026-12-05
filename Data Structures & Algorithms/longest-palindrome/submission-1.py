class Solution:
    def longestPalindrome(self, s: str) -> int:
        counts = {}
        for ch in s:
            if ch in counts:
                counts[ch] = counts[ch] + 1
            else:
                counts[ch] = 1
        length = 0
        for ch in counts:
            count = counts[ch]
            if count % 2 == 0:
                length = length + count
            else:                     
                length = length + (count - 1)
        if length < len(s):
            length = length + 1

        return length


