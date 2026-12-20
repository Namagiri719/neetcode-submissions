class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output = set()
        n = len(nums)

        for i in range(n - 2):
            l, r = i + 1, n - 1
            while l < r:
                if nums[l] + nums[r] == -nums[i]:
                    output.add((nums[i], nums[l], nums[r]))
                    l += 1
                    r -= 1
                elif nums[l] + nums[r] < -nums[i]:
                    l += 1
                else:
                    r -= 1

        return [list(triplet) for triplet in output]