class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        for num in nums:
            counts[num] += 1
        buckets = [[] for _ in range(len(nums) + 1)]
        for num,freq in counts.items():
            buckets[freq].append(num)
        results = []
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                results.append(num)
                if len(results) == k:
                    return results
        return results
        # return results
        # sorted_freq = sorted(counts, key=counts.get, reverse=True)
        # return sorted_freq[:k]
