class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if needle == "" : return 0
        
        for i in range(len(haystack)+1-len(needle)):
            for j in range(len(needle)):
                if haystack[i+j] != needle[j]:
                    break 
                if j == len(needle)-1:
                    return i
                
        return -1
    
    def strStr(self,haystack:str,needle:str)->int:
        if needle == "" : return 0
        
        for i in range(len(haystack)-len(needle)):
            for j in range(len(needle)):
                if haystack[i+j] != needle[j]:
                    break
                if j == len(needle)-1:
                    return i
        
        return -1            

    def strStr1(self,haystack:str,needle:str)->int:
        if needle == "" : return 0
        
        for i in range(len(haystack)-len(needle)):
            for j in range(len(needle)):
                if haystack[i+j] != needle[j]:
                    break
                if j == len(needle)-1:
                    return i
        
        return -1
sol = Solution()
print(sol.strStr1(haystack="hello",needle="ll"))