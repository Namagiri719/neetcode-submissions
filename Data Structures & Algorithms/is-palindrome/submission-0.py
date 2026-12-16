class Solution:
    def isPalindrome(self, s: str) -> bool:
        v = "".join(a.lower() for a in s if a.isalnum())
        if len(list(v)) < 2:
            return True
        bang = [a for a in v]
        j = len(list(v))//2
        k = len(list(v))
        for i in range(j):
            if (bang[i] != bang[k - i - 1]): 
                return False
        return True