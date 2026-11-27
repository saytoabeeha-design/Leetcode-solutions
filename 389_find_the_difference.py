class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        hashmap = {}
        for n in s:
            if n in hashmap:
                hashmap[n] += 1
            else:
                hashmap[n] = 1
        for m in t:
            if m in hashmap and hashmap[m] == 0:
                return m 
            if m in hashmap and hashmap[m] > 0:
                hashmap[m] -= 1
            elif all(value == 0 for value in hashmap.values()):
                return m
                
     