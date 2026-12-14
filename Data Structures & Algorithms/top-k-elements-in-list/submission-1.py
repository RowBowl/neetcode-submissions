class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        if len(nums) == 1:
            return [nums[0]]
        for num in nums:
            counts[num] += 1
        sortedFreq = sorted(counts, key=counts.get, reverse=True)
        return sortedFreq[:k]
