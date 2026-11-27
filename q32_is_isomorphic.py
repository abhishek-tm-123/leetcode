class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        map_s_to_t ={}
        map_t_to_s ={}
        
        for i in range(len(s)):
            ch_s = s[i]
            ch_t = t[i]
            if ((ch_s in map_s_to_t and map_s_to_t[ch_s] != ch_t)
                or (ch_t in map_t_to_s and map_t_to_s[ch_t] !=ch_s)):
                return False
            
            map_s_to_t[ch_s] = ch_t
            map_t_to_s[ch_t] = ch_s
            
        return True
    
    def isIsomorphic1(self,s:str,t:str)->bool:
        map_s_to_t = {}
        map_t_to_s = {}
        
        for i in range(len(s)):
            ch_s = s[i]
            ch_t = t[i]
            
            if (
                (ch_s in map_s_to_t and map_s_to_t[ch_s] != ch_t) or
                (ch_t in map_t_to_s and map_t_to_s[ch_t] != ch_s)
            ):
                return False
            
            map_s_to_t[ch_s] = ch_t
            map_t_to_s[ch_t] = ch_s
        return True
                
sol =Solution()
print(sol.isIsomorphic1(s = "f11", t = "b22"))