class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        k = k%len(nums)
        n = nums[-k:]
        del nums[-k:]
        nums[0:0] = n
        '''nums[:] = nums[-k:] + nums[:-k]'''