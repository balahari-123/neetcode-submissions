class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        arr1 = [0] * 26
        arr2 = [0] * 26
        for i in s:
            arr1[ord(i) - 97] += 1
        for i in t:
            arr2[ord(i) - 97] += 1
        for i in range(26):
            if arr1[i] != arr2[i]:
                return False
        return True