class Solution:
    def minWindow(self, s: str, t: str) -> str:
        res = ""
        minLength = float("infinity")

        countT = {}
        for char in t:
            countT[char] = countT.get(char, 0) + 1
        has, need = 0, len(countT)

        countS = {}
        start, end = 0, 0

        while end < len(s):
            countS[s[end]] = countS.get(s[end], 0) + 1 #increase freq of char
            if s[end] in countT and countS[s[end]] == countT[s[end]]:
                has += 1
                while has == need and start <= end:
                    if minLength > end - start + 1:
                        minLength = end - start + 1
                        res = s[start:end + 1]
                    countS[s[start]] -= 1
                    if s[start] in countT and countS[s[start]] < countT[s[start]]:
                        has -= 1
                    start += 1
            end += 1
        return res