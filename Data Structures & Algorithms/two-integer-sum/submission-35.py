class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic={}
        for i,x in enumerate(nums):
            need = target - x
            if need in dic:
                return[dic[need], i]
            dic[x]=i