class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        MAX = 0
        i = 0
        n = len(nums)

        while i<n:
            if nums[i] == 1:
                count = 0
                while i<n and nums[i] == 1:
                    count+=1
                    i+=1
                if MAX<count:
                    MAX = count
            else:
                i+=1
        return MAX                    