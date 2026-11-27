class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        magazine_count = {}
        
        for c in magazine:
            magazine_count[c] = magazine_count.get(c,0)+1
            
        for c in ransomNote:
            if c not in magazine_count:
                return False
            elif magazine_count[c] == 1:
                del magazine_count[c]
            else:
                magazine_count[c] -= 1
        return True
        
    def canConstruct1(self,ransomNote:str,magazine:str)->bool:
        magazine_count = {}
        
        for c in magazine:
            magazine_count[c] = magazine_count.get(c,0)+1
            
        for c in ransomNote:
            if c not in magazine_count:
                return False
            elif magazine_count[c] == 1:
                del magazine_count[c]
            else:
                magazine_count[c]-=1
        return True
        
sol = Solution()
print(sol.canConstruct1(ransomNote = "aa", magazine = "aab"))