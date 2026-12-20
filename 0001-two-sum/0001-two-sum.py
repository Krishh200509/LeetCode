class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        complement = {}
        for i,x in enumerate(nums):
            if x in complement:
                return [i,complement[x]]
            complement[target-x] = i

        return None


