class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        i = 0
        j = 0
        start = 0

        while i < len(haystack):
            if haystack[i] == needle[j]:
                i += 1
                j += 1

                if j == len(needle):
                    return start

            else:
                start += 1
                i = start
                j = 0

        return -1
