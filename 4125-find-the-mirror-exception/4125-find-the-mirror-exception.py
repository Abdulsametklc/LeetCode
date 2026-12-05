class Solution(object):
    def findMirrorException(self, nums):
        if len(nums) == 1 and len(str(nums[0])) == 1:
            return -1

        for i in range(len(nums)):
            a = int(str(nums[i])[::-1])
            if a  not in nums:
                return nums[i]
        return -1