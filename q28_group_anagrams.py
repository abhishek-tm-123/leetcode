from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res_hashmap = defaultdict(list)
        
        for s in strs:
            count = [0] * 26
            for c in s:
                
                count[ord(c) - ord("a")] +=1
                
            res_hashmap[tuple(count)].append(s)
            
        return res_hashmap.values()
    
    def groupAnagrams2(self,strs: list[str]) -> list[list[str]]:
        res_hashmap = defaultdict(list)
        
        for s in strs:
            count = [0]*26
            
            for c in s:
                count[ord(c) - ord("a")] += 1
                
            res_hashmap[tuple(count)].append(s)
            
        print(res_hashmap)
        
        return list(res_hashmap.values())
    
    def groupAnagrams3(self,strs:list[str])->list[list[str]]:
        res = defaultdict(list)
        
        for st in strs:
            count = [0]*26
            for ch in st:
               count[ord(ch)-ord("a")]+=1
            res[tuple(count)].append(st)

        return list(res.values())
                
        
            
sol = Solution()
print(sol.groupAnagrams3(strs = ["eat","tea","tan","ate","nat","bat"]))