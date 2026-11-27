class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t) : return False
        s_hashmap ={}
        t_hashmap ={}

        for i in  range(len(s)):
            s_hashmap[s[i]] = s_hashmap.get(s[i],0) + 1
            t_hashmap[t[i]] = t_hashmap.get(t[i],0) + 1
            
        if s_hashmap == t_hashmap :
            return True
        else:
            return False
        
    def isAnagram1(self,s:str,t:str)->bool:
        if len(s)!=len(t) : return False
        s_count = {}
        t_count = {}
        for i in range(len(s)):
            s_count[s[i]] = s_count.get(s[i],0)+1
            t_count[t[i]] = t_count.get(t[i],0)+1
            
        if s_count == t_count:
            return True
        else:
            return False
        
sol = Solution()
print(sol.isAnagram(s="listen",t="silet"))