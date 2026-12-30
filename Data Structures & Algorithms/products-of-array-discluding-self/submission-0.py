class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1] * len(nums)
        run = 1
        for i in range(len(nums)):
            output[i] *= run
            run *= nums[i]
        
        r=1
        for i in range(len(nums)-1,-1,-1):
            output[i] *= r
            r *= nums[i]
        return output
        

