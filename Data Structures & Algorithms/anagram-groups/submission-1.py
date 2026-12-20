class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        seen = {}
        for s in strs:
            sor = "".join(sorted(s))
            if sor not in seen:
                seen[sor] = len(ans)
                ans.append([])
            ans[seen[sor]].append(s)
        return ans
