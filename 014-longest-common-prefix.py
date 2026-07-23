class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        s = ""
        i = 1
        while:
            a = strs[0][0:i]
            for s in strs:
                if s[0:i] != a:
                    return s
            s += a
            i += 1        
        return s
