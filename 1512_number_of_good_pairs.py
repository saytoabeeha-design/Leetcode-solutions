class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        ans = 0
        hashmap = {}
        for n in nums :
            if n in hashmap:
                hashmap[n] += 1
            else:
                hashmap[n] = 1

        for value in hashmap.values():
            a = value*(value -1)//2
            ans += a
        return ans 
  