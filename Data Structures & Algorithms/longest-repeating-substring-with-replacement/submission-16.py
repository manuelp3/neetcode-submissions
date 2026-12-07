class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        start, end = 0, 1
        count[s[start]] = 1
        if not s:
            return 0
        max_length = 1
        high = 1

        while end < len(s):
            count[s[end]] = count.get(s[end], 0) + 1
            length = end - start + 1
            high = max(high, count[s[end]])

            while length - high > k and start <= end:
                count[s[start]] -= 1
                start += 1
                length = end - start + 1
                high = max(high, count[s[end]])
            max_length = max(max_length, length)
            end += 1
        return max_length