class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        a = 1
        result = ""
        for i,alph in enumerate(strs[0]):
            while a < len(strs):
                if i >= len(strs[a]) or strs[0][i] != strs[a][i]:
                    return result
                a += 1
            result += alph
            a = 1
                    
        return result 
