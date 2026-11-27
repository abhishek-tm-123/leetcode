class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)
        longest = 0
        for num in nums:
            if (num - 1) not in num_set:
                length=0
                while (num+length) in num_set:
                    length+=1
            longest = max(longest,length)
            
        return longest
    
    def longestConsecutive1(self,nums:list[int])->int:
        num_set = set(nums)
        longest = 0
        for num in num_set:
            if (num-1) not in num_set:
                length=0
                while (num+length) in num_set:
                    length+=1
                longest = max(longest,length)
        return longest
                
sol = Solution()
print(sol.longestConsecutive1(nums = [0,3,7,2,5,8,4,6,0,1]))