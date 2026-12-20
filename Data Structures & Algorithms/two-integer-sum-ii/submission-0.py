class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        output = []
        l, r = 0, len(numbers) - 1
        while l < r:
            if numbers[l] + numbers[r] == target:
                output.append(l + 1)
                output.append(r + 1)
                return output
            elif numbers[l] + numbers[r] < target:
                l += 1
            else:
                r -= 1