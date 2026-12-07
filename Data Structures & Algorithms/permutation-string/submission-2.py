class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_count = {}
        for char in s1:
            s1_count[char] = s1_count.get(char, 0) + 1
        
        # print(s1_count)
        
        s2_count = {}
        for i in range(0, len(s1) - 1, 1):
            s2_count[s2[i]] = s2_count.get(s2[i], 0) + 1
        
        # print(s2_count)
        
        start, end = 0, len(s1) - 1

        # print()

        while end < len(s2):
            s2_count[s2[end]] = s2_count.get(s2[end], 0) + 1
            # print(s1_count, s2_count)
            if s1_count == s2_count:
                return True
            s2_count[s2[start]] -=1
            if s2_count[s2[start]] == 0:
                del s2_count[s2[start]]
            start += 1
            end += 1
        return False