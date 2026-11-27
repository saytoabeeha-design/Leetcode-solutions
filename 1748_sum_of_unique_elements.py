class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        ans = 0
        hashmap = {}
        for n in nums:
            if n in hashmap:
                hashmap[n] += 1
            else:
                hashmap[n] = 1
        for keys, value in hashmap.items():
             if value == 1:
                 ans += keys
        return ans
 