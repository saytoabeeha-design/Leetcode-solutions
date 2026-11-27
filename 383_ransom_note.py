class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        hashmap = {}
        for n in ransomNote:
            if n in hashmap:
                hashmap[n] += 1
            else :
                hashmap[n] = 1
        for m in magazine:
            if m in hashmap and hashmap[m] > 0:
                hashmap[m] -= 1
            if all(value == 0 for value in hashmap.values()):
                return True
        return False
          