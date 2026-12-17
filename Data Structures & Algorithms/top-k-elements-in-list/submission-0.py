class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        boom = Counter(nums)
        bam = list(boom.values())
        bang = sorted(bam)
        blam = bang[-k: ]
        Kablam = []
        for num, freq in boom.items():
            if freq in blam:
                Kablam.append(num)
                if len(Kablam) == k:
                    break
            
        return Kablam

        