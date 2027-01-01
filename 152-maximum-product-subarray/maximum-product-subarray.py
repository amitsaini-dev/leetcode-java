class Solution:
    def maxProduct(self, nums: list[int]) -> int:
         maxProduct=nums[0]
         minProduct=nums[0]
         result=nums[0]

         for num in nums[1:]:
             tempMax=max(num,maxProduct*num,minProduct*num)
             minProduct=min(num,maxProduct*num,minProduct*num)
             maxProduct=tempMax

             result=max(result,maxProduct)
        
         return result
             