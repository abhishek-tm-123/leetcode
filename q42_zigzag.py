class Solution:
    def convert(self,s:str,numRows:int)->str:
        if numRows == 1:return s
        
        res=""
        
        for r in range(numRows):
            increment = 2 * (numRows-1)
            for i in range(r,len(s),increment):
                res+=s[i]
                if (r>0 and r<numRows-1) and (i+increment-(r*2)<len(s)):
                    res+=s[i+increment-(r*2)]
                
        return res
    
    def convert1(self,s:str,numRows:int)->str:
        res = ""
        for r in range(numRows):
            increment = 2 * (numRows -1)
            for i in range(r,len(s),increment):
                res+=s[i]
                if (r>0 and r < numRows-1) and (i+increment-(2*r) < len(s)):
                    res+=s[i+increment-(2*r)]
        return res
            
    def convert2(self,s:str,numRows:int)->str:
        res=""
        for r in range(numRows):
            increment = 2 * (numRows -1)
            for i in range(r,len(s),increment):
                res+=s[i]
                if (r>0 and r<numRows-1) and (i+increment-(2*r) < len(s)):
                    res+=s[i+increment-(r*2)]
        return res
    
sol = Solution()
    
print(sol.convert("PAYPALISHIRING",4))
print(sol.convert1("PAYPALISHIRING",4))
print(sol.convert2("PAYPALISHIRING",4))
