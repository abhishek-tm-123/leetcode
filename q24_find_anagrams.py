class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        if len(p)>len(s):return []
        s_count = {}
        p_count = {}
        for i in range(len(p)):
            p_count[p[i]] = 1+ p_count.get(p[i],0) 
            s_count[s[i]] = 1+ s_count.get(s[i],0) 
            
        res = [0] if p_count == s_count else []
        
        left = 0
        
        for right in range(len(p),len(s)):
            s_count[s[right]] = s_count.get(s[right],0)+1
            s_count[s[left]] -= 1
            
            if s_count[s[left]] == 0:
                s_count.pop(s[left])
            left+=1  
            if s_count == p_count :
                res.append(left)
                
        return res
    
    def findAnagrams2(self,s:str,p:str) -> list[int]:
        if len(p) > len(s):return []
        s_count = {}
        p_count = {}
        for i in range(len(p)):
            p_count[p[i]] = 1+ p_count.get(p[i],0)
            s_count[s[i]] = 1+ s_count.get(s[i],0)
            
        res = [0] if p_count == s_count else []
        
        left = 0
        for right in range(len(p),len(s)):
            s_count[s[right]] = s_count.get(s[right],0)+1
            s_count[s[left]] -= 1
            
            if s_count[s[left]] == 0:
                s_count.pop(s[left])
                
            left+=1
            
            if s_count == p_count:
                res.append(left)
                
        return res
            
    def findanagrams3(self,s:str,p:str)->list[int]:
        if len(p)>len(s) : return []
        s_count = {}
        p_count = {}
        for i in range(len(p)):
            s_count[s[i]] = s_count.get(s[i],0)+1
            p_count[p[i]] = p_count.get(p[i],0)+1
            
        res = [0] if s_count == p_count else []
        
        left = 0
        for right in range(len(p),len(s)):
            s_count[s[right]] = s_count.get(s[right],0)+1
            s_count[s[left]] -= 1
            
            if s_count[s[left]] == 0:
                s_count.pop(s[left])
                
            left+=1
            
            if s_count == p_count:
                res.append(left)
        
        return res
        
    
sol = Solution()
print(sol.findanagrams3(s = "cbaebabacd", p = "abc"))
        