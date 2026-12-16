class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        bing, bang = list(s), list(t)
        boom, bam = dict(Counter(bing)), dict(Counter(bang))
        if boom == bam:
            return True

        return False