class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        S = list(map(str, s.split()))
        T = list(map(str, t.split()))
        return (sorted(s) == sorted(t)) and (len(s) == len(t))