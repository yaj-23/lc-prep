# Time/space: O(n) average | Space: O(n)
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        x = {}
        used = set()
        for i in range(len(s)):
            if(s[i] in x):
                if(x.get(s[i], 0) != t[i]):
                    return False
            elif(t[i] in used):
                return False
            else:
                x[s[i]] = t[i]
                used.add(t[i])
        return True
