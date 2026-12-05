class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        start, end = 0, 1
        seen = set()
        if not s:
            return 0
        max_length = 1
        seen.add(s[start])

        while end < len(s):
            while s[end] in seen and start < end:
                seen.remove(s[start])
                start += 1
                seen.add(s[start])
            length = end - start + 1
            max_length = max(max_length, length)
            seen.add(s[end])
            end += 1
        return max_length