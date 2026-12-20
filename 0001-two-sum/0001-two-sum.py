class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums) - 1):
            ex = target - nums[i]
            extra = nums[i + 1:]
            if ex in extra:
                return [i, extra.index(ex) + i + 1]

