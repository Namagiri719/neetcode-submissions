class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if dict(Counter(list(s))) == dict(Counter(list(t))):
            return True

        return False