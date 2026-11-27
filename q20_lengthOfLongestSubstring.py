class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        char_set = set()
        res=0
        for right in range(len(s)):
            while s[right] in char_set:
                char_set.remove(s[left])
                left+=1
            char_set.add(s[right])
            res = max(res,right - left +1)
                
        print(res)
        
    def lengthOfLongestSubstring1(self,s:str)->int:
        left=0
        charset = set()
        res=0
        for right in range(len(s)):
            while s[right] in charset:
                charset.remove(s[left])
                left+=1
            charset.add(s[right])
            res = max(res,right-left+1)
        print(res)
        return res

    def lengthOflongestSubstring2(self,s:str)->int:
        charset = set()
        left=0
        res=0
        for right in range(len(s)):
            while s[right] in charset:
                charset.remove(s[left])
                left+=1
            charset.add(s[right])
            res=max(res,right-left+1)
        return res
        
        
sol = Solution()

print(sol.lengthOflongestSubstring2(s="abcabcbb"))
