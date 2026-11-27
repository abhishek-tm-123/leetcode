class Solution:
    def longest_common_prefix(self,strs:list[str])->str:
        
        res = ""
        
        for i in range(len(strs[0])):
            for s in strs:
                if i > len(s) or s[i] != strs[0][i]:
                    return res
            res += strs[0][i]
                
        return res
            
    def longest_common_prefix(self,strs:list[str])->str:
        res = ""
        
        for i in range(len(strs[0])):
            for s in strs:
                if i > len(s) or s[i] != strs[0][i]:
                    return res
            res+=strs[0][i]
                
        return res
            
    def longest_common_prefix(self,strs:list[str])->str:
        res=""
        for i in range(len(strs)):
            for s in strs:
                if i > len(s) or s[i] != strs[0][i]:
                    return res
            res+=strs[0][i]
            
        return res
sol = Solution()

print(sol.longest_common_prefix(strs = ["flower","flow","flight"]))