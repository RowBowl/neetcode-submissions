class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        counts = defaultdict(int)
        for letter in s:
            counts[letter] += 1
        for letter in t:
            counts[letter] -= 1
            if counts[letter] < 0:
                return False
        return True
# Input: s = "racecar", t = "carrace"