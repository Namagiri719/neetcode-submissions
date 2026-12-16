class Solution:
    def hammingWeight(self, n: int) -> int:
        output = 0
        for i in range(32):
            if 2**(32-i) >= n >= 2**(31 - i):
                output += 1
                n += -(2**(31 - i))
        return output
