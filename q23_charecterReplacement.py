class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left=0
        count_hashmap = {}
        res = 0
        maxf = 0
        for right in range(len(s)):
            count_hashmap[s[right]] = count_hashmap.get(s[right],0)+1
            maxf = max(maxf,count_hashmap[s[right]])
            
            while (right-left + 1 ) - maxf > k:
                count_hashmap[s[left]] -= 1
                left+=1
                
            
            res=max(res,(right-left)+1)
            
        return res
    
    def characterReplacement1(self,s:str,k:int)->int:
        count_hashmap = {}
        left = 0
        res = 0
        for right in range(len(s)):
            count_hashmap[s[right]] = count_hashmap.get(s[right],0)+1
            
            while (right-left)+1 - max(count_hashmap.values()) > k:
                count_hashmap[s[left]] -= 1
                left+=1
                
            res = max(res,right-left+1)
        return res
            
sol = Solution()
print(sol.characterReplacement1(s = "AABABBA", k = 1))