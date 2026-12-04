class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped = {}

        for word in strs:
            count = [0] * 26
            for char in word:
                charnum = ord(char) - ord('a')
                count[charnum] += 1
            if tuple(count) in grouped:
                grouped[tuple(count)].append(word)
            else:
                grouped[tuple(count)] = [word]

        test = list(grouped.values())
        return test