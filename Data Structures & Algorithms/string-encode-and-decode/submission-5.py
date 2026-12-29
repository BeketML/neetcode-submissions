class Solution:

    def encode(self, strs) -> str:
        res = ""
        for word in strs:
            res += str(len(word)) + "#" + word
        
        return res

    def decode(self, s) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = s.find("#", i)
            length = int(s[i:j])
            res.append(s[j + 1: j + 1 + length])
            i = j + 1 + length


        return res