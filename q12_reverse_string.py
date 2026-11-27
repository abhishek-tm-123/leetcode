class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        left = 0
        right = len(s)-1
        while left<right:
            s[left],s[right] = s[right],s[left]
            left+=1
            right-=1
        print(s)
 
    def reverseString1(self,s:list[str])->None:
        left = 0
        right = len(s)-1
        while left<right:
            s[left],s[right]=s[right],s[left]
            left+=1
            right-=1
            
        print(s)       
sol = Solution()
sol.reverseString1(["h","e","l","l","o"])