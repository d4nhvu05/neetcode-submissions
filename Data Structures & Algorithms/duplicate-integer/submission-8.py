class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        same = set()
        for x in nums:
            if x in same:
                return True 
            if x not in same:
                same.add(x)
        return False
               
            
        
        