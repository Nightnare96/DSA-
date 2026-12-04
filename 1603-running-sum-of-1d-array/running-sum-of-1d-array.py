class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        n = len(nums)
        pre = [0] * n
        pre[0] = nums[0]
        for i in range (1,n):
            pre[i] = pre[i-1] + nums[i]
            i += 1

        return pre
        