class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        hashmap = {}
        for n in nums :
            if n in hashmap :
                return True 
            else : 
                hashmap[n] = 1
        return False 
        