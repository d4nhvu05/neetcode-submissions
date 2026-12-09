class Solution:
    def twoSum(self, nums, target):
        arr = sorted((x, i) for i, x in enumerate(nums))  # (giá trị, index gốc), sắp theo giá trị
        left, right = 0, len(arr) - 1
        while left < right:
            s = arr[left][0] + arr[right][0]
            if s == target:
                return sorted([arr[left][1], arr[right][1]])  # index nhỏ đứng trước
            elif s < target:
                left += 1
            else:
                right -= 1

        