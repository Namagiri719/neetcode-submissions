class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        for i in range(len(nums) + 1):
            for j in range(len(nums)):
                if nums[j] != i and j != len(nums) - 1:
                    pass
                if nums[j] != i and j == len(nums) - 1:
                    return i
                if nums[j] == i:
                    break