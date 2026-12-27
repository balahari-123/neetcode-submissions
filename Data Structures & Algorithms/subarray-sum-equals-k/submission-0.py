class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        sum = 0
        seen = {0: 1}
        ans = 0
        for num in nums:
            sum += num
            ans += seen.get(sum - k, 0)
            seen[sum] = 1 + seen.get(sum, 0)
        return ans