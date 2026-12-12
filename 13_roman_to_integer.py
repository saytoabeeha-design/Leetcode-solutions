class Solution:
    def romanToInt(self, s: str) -> int:
        ans = 0
        i = 0
        k = { "I" : 1, "V" : 5, "X" : 10, "L" : 50, "C" : 100, "D" : 500, "M" : 1000 }
        while i < len(s) - 1:
            if k[s[i]] == k[s[i+1]]:
                ans += k[s[i]]
                i += 1
            elif k[s[i]] > k[s[i+1]]:
                ans += k[s[i]]
                i += 1
            elif k[s[i]] < k[s[i+1]]:
                a = k[s[i+1]] - k[s[i]]
                ans += a
                i += 2
            
        if i == len(s)-1:
                ans += k[s[i]]
            
        return ans 
                

         
        
        
        