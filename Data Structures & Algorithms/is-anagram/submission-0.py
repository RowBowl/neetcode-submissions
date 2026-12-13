class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sLetters = defaultdict(int)
        tLetters = defaultdict(int)
        for letter in s:
            sLetters[letter] += 1
        for letter in t:
            if letter not in sLetters:
                return False
            else:
                tLetters[letter] += 1
        return sLetters == tLetters
# Input: s = "racecar", t = "carrace"