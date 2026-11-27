class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count_hashmap = {}
        frequency = [[] for i in range(len(nums))]
        
        for num in nums:
            count_hashmap[num] = count_hashmap.get(num,0)+1
            
        for num,count in count_hashmap.items():
            frequency[count].append(num)
        res = []
        for i in range(len(nums)-1,0,-1):
            for n in frequency[i]:
                res.append(n)
                
                if len(res) == k:
                    return res
    
    def topKFrequent1(self,nums:list[int],k:int) -> list[int]:
        count_hashmap = {}
        freq = [[] for i in range(len(nums)+1)]
        
        for num in nums:
            count_hashmap[num] = count_hashmap.get(num,0)+1
            
        for num,count in count_hashmap.items():
            freq[count].append(num)
            
        res=[]
        for i in range(len(freq)-1,0,-1):
            for n in freq[i]:
                res.append(n)
                
                if len(res) == k:
                    return res
            
    def topKFrequent2(self,nums:list[int],k:int)->list[int]:
        count_hashmap={}
        for num in nums:
            count_hashmap[num] = count_hashmap.get(num,0)+1
        
        frequency = [[] for i in range(len(nums))]
        
        for num,count in count_hashmap.items():
            frequency[count].append(num)
        
        res = []
        
        for i in range(len(nums)-1,-1,-1):
            for num in frequency[i]:
                res.append(num)
                
                if len(res) == k:
                    return res
        
    def topkfrequent3(self,nums:list[int],k:int)->list[int]:
        count_hashmap = {}
        
        for num in nums:
            count_hashmap[num] = count_hashmap.get(num,0)+1
            
        frequency = [[] for num in nums]
        
        for num,count in count_hashmap.items():
            frequency[count].append(num)
            
        res=[]
        
        for i in range(len(nums)-1,-1,-1):
            for n in frequency[i]:
                res.append(n)
                
                if len(res)==k:
                    return res                        
                
        
sol = Solution()
print(sol.topkfrequent3(nums = [1,1,1,1,2,2,3,4,4,4,4], k = 3))