class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        S = list(map(str, s.split()))
        T = list(map(str, t.split()))
        if sorted(s) == sorted(t):
            return True
        else:
            return False