class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = {}
        for key, value in enumerate(nums):
            if(value in seen):
                return True
            seen[value] = key
        return False