class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        s_list = s.split(" ")
        if len(pattern)!=len(s_list):return False
        map_p_to_s = {}
        map_s_to_p = {}
        
        for i in range(len(pattern)):
            pattern_ch = pattern[i]
            s_word = s_list[i]
            
            if ((pattern_ch in map_p_to_s and map_p_to_s[pattern_ch] != s_word) or (s_word in map_s_to_p and map_s_to_p[s_word] != pattern_ch)):
                return False
            
            map_p_to_s[pattern_ch] = s_word
            map_s_to_p[s_word] = pattern_ch
            
            print(map_s_to_p,map_p_to_s)
            
        return True
    
    def wordPattern1(self,pattern:str,s:str)->bool:
        s_list = s.split()
        map_s_to_p = {}
        map_p_to_s = {}
        
        for i in range(len(s_list)):
            p_ch=pattern[i]
            s_word=s_list[i]
            
            if(
                (p_ch in map_p_to_s and map_p_to_s[p_ch] != s_word) or
                (s_word in map_s_to_p and map_s_to_p[s_word] != p_ch)
            ):
                return False
            
            map_s_to_p[s_word]=p_ch
            map_p_to_s[p_ch]=s_word
        return True
    
    
sol = Solution()
print(sol.wordPattern1(pattern = "abba", s = "dog cat cat dog"))