class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for string in strs:
            res += f"{len(string)}#"
            res += string
        print(res)
        return res
    def decode(self, s: str) -> List[str]:
        res = []
        start = end = 0
        while start < len(s):
            while s[end] != "#":
                end += 1
            length = int(s[start:end])
            string = s[end+1:end+length+1]
            # for i in range(length):
            #     string += s[end + i + 1]
            end += length + 1
            start = end
            res.append(string)
        return res