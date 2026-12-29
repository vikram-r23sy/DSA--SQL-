class Solution:
    def maximumDifference(self, nums: list[int]) -> int:
        r=len(nums)
        ans=-1
        for i in range(r):
            for j in range(i+1,r):
                if nums[i]<nums[j]:
                    temp=nums[j]-nums[i]
                    ans=max(ans,temp)
        return ans
                
        


        