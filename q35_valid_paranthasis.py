class Solution:
    def isValid(self,s:str)->bool:
        brackets = {"{":"}","(":")","[":"]"}
        stack = []
        
        for ch in s:
            if (ch in brackets):
                stack.append(ch)
            else:
                if not stack or brackets[stack.pop()] != ch:
                    return False
                
        return not stack
    
    def isValid1(self,s:str)->bool:
        brackets = {"{":"}","[":"]","(":")"}
        stack = []
        for c in s:
            if c in brackets:
                stack.append(c)
            else:
                if not stack or brackets[stack.pop()] != c:
                    return False
        return not stack
sol = Solution()

print(sol.isValid("()[]{"))