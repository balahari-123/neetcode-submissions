class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        for i in range(len(nums)):
            wanted = target - nums[i]
            if wanted in map:
                return [map[wanted], i]
            map[nums[i]] = i
         