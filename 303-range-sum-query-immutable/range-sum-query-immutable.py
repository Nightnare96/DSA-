class NumArray:

    def __init__(self, nums: list[int]):
        n = len(nums)
        self.pre =[0]
        for i in range (n):
            self.pre.append(self.pre[-1] + nums[i])

        
        

    def sumRange(self, left: int, right: int) -> int:
        return self.pre[right+1] - self.pre[left]
        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)