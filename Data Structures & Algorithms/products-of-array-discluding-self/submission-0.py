class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        pseudo = 1
        pseudoku = 1
        output = []
        for i in range(len(nums)):
            product *= nums[i]
        for i in range(len(nums)):
            if nums[i] != 0:
                output.insert(i, product//nums[i])
            else:
                for j in range(i):
                    pseudo *= nums[j]
                for j in range(i + 1, len(nums)):
                    pseudoku *= nums[j]
                output.insert(i, pseudo * pseudoku)

        return output