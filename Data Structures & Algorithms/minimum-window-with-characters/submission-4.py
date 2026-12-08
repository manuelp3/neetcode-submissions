class Solution:
    def minWindow(self, s: str, t: str) -> str:
        countT = {}
        need = 0
        for char in t:
            countT[char] = countT.get(char, 0) + 1
        # print(countT)

        need = len(set(countT))
        # print(need)

        start, end = 0, 0
        countS = {}
        has = 0
        res = ""
        while end < len(s):
            # print(s[start:end + 1])
            countS[s[end]] = countS.get(s[end], 0) + 1
            if s[end] in countT:
                if countS.get(s[end]) == countT.get(s[end], 0):
                    has += 1
                while has == need and start <= end:
                    if not res or (len(res) > end - start + 1):
                        res = s[start:end + 1]
                    countS[s[start]] = countS.get(s[start], 0) - 1
                    if s[start] in countT and countS.get(s[start]) < countT.get(s[start], 0):
                        has -= 1
                    start += 1
            end += 1
        return res