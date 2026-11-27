class Solution:
    def compress(self, chars: list[str]) -> int:
        i = 0
        write = 0
        
        while i< len(chars):
            counter = 0
            curr_char=chars[i]
            while i<len(chars) and curr_char == chars[i]:
                counter+=1
                i+=1
                
            chars[write] = curr_char
            write+=1
            
            if counter>1:
                for digit in str(counter):
                    chars[write]=digit
                    write+=1
        print(chars[:write])
        return write
    
    def compress(self,chars:list[str])->int:
        i=0
        write=0
        
        while i < len(chars):
            counter = 0
            curr_char = chars[i]
            while i < len(chars) and curr_char == chars[i]:
                counter+=1
                i+=1
                
            chars[write]=curr_char
            write+=1
            
            if counter > 1:
                for digit in str(counter):
                    chars[write] = digit
                    write+=1
            
        print(chars[:write])
        
        return write          
          
    def compress(self,chars:list[str])->int:
        i=0
        write=0
        while i < len(chars):
            counter = 0
            curr_char = chars[i]
            
            while i<len(chars) and curr_char == chars[i]:
                counter+=1
                i+=1
                
            chars[write] = curr_char
            write+=1
            
            if counter>1 :
                for digit in str(counter):
                    chars[write]=digit
                    write+=1
                    
        print(chars[:write])
        return write 
            
            
sol = Solution()
print(sol.compress(["a","a","b","b","c","c","c"]))