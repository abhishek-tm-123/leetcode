class Solution:
    def reverseWords(self,s:str)->str:
        words = s.split()
        words.reverse()
        return " ".join(words)
    def reverseWords1(self,s:str)->str:
        res = ""
        i = len(s)-1
        
        while i >= 0:
            
            if s[i] == " ":
                i -= 1
                continue
    
            end = i
            
            while i>=0 and s[i] != " ":
                i -= 1
                
            word = s[i+1:end+1]          
            
            if res:
                res+=" "
            
            res+=word
        
        return res          
        
    def reverseWords2(self,s:str)->str:
        res=""
        i = len(s)-1
        while i >= 0:
            if s[i] == " ":
                i-=1
                continue
            
            end = i 
            
            while i >= 0 and s[i] != " ":
                i-=1
                
            word = s[i+1:end+1]
            
            if res:
                res+=" "
            
            res+=word
        return res
        
        
sol = Solution()
print(sol.reverseWords1(s = "the sky is blue"))
print(sol.reverseWords2(s= "  hello world  "))