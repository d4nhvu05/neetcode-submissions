class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        same = set()
        for x in nums:
            if x in same:
                return True
            same.add(x)
        return False
        